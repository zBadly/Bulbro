extends Node
## Spielszene für den Grafik-Abgleich (Phase 16, Stufe 3): springt in eine Welle, spawnt die gewünschten Gegner
## im Ring um den Spieler und speichert Screenshots in echter Größe. Waffen feuern nur mit fire=1, der Spieler ist unverwundbar.
## godot --path . res://tools/figure_scene.tscn -- --mute --save=user://shot_figures.json out=<ordner> tag=<name>
##   wave=8 enemies=schattenling:6,motte:8 character=standardbirne extra_wait=5 radius=430
##   weapons=funkenpistole,kabelpeitsche (Standard: WEAPONS)
##   pets=igel,funkenspatz (Begleiter, so viele wie Plätze) towers=lampenturm,heilturm (in einer Reihe über dem Spieler)
##   shots=0.5,1.3: Zeitpunkte der Screenshots nach dem Spawn (Sekunden)
##   fire=1: Waffen feuern (Projektile, Treffer, Drops im Bild)
##   screen=level_up: Level-up-Auswahl statt Gegnern -> <tag>_level_up.png
##   Shop-Bild statt Gegnern: items=kleiner_akku,lupe (Besitz) offers=tesla_spule,supernova (Angebote) -> <tag>_shop.png
## Ein Lauf zählt als Admin-Run (keine Freischaltungen/Statistiken).

const MAIN_SCENE: String = "res://scenes/world/main.tscn"
const WEAPONS: Array[String] = ["funkenpistole", "kabelpeitsche", "glasscherbe", "lampenhammer"]
const RING_RADIUS: float = 430.0
const RING_STEP: float = 80.0
const TOWER_STEP: float = 110.0
const TOWER_ROW_Y: float = -170.0
const SHOT_TIMES: Array[float] = [0.5, 1.3]


func _ready() -> void:
	var args: Dictionary = {"out": "", "tag": "szene", "wave": "8", "enemies": "", "character": "standardbirne", "extra_wait": "5", "radius": str(RING_RADIUS), "weapons": ",".join(WEAPONS), "items": "", "offers": "", "pets": "", "towers": "", "screen": "", "fire": "0", "shots": ""}
	for arg: String in OS.get_cmdline_user_args():
		if "=" in arg and not arg.begins_with("--"):
			args[arg.get_slice("=", 0)] = arg.get_slice("=", 1)
	seed(8)
	await get_tree().process_frame
	GameState.set_run_setup(load("res://data/characters/%s.tres" % args["character"]), null, load("res://data/difficulties/spannung_0.tres"))
	var main: Node = load(MAIN_SCENE).instantiate()
	get_tree().root.add_child(main)
	var arena: Node = main.get_node("Arena")
	var player: Node = arena.get("player")
	for i in 5:
		await get_tree().process_frame
	GameState.admin.used = true
	GameState.admin.infinite_hp = true
	var slots: Node = player.get("weapon_slots")
	for path: String in String(args["weapons"]).split(",", false):
		slots.call("add_weapon", load("res://data/weapons/%s.tres" % path), 1)
	if args["fire"] != "1":
		slots.process_mode = Node.PROCESS_MODE_DISABLED
	var pet_slots: Node = player.get("pet_slots")
	for id: String in String(args["pets"]).split(",", false):
		if not pet_slots.call("is_full"):
			pet_slots.call("add_pet", load("res://data/pets/%s.tres" % id), 1)
	var manager: Node = arena.get("wave_manager")
	var center: Vector2 = (player as Node2D).global_position
	manager.call("admin_jump_to_wave", int(args["wave"]))
	await _seconds(0.5)
	var tower_ids: PackedStringArray = String(args["towers"]).split(",", false)
	for index in tower_ids.size():
		var offset: Vector2 = Vector2((index - (tower_ids.size() - 1) * 0.5) * TOWER_STEP, TOWER_ROW_Y)
		arena.get("towers").call("build", load("res://data/structures/%s.tres" % tower_ids[index]), 1, center + offset)
	if args["screen"] == "level_up":
		await _level_up_shot(args)
		return
	if args["items"] != "" or args["offers"] != "":
		await _shop_shot(arena, player, args)
		return
	await _seconds(float(args["extra_wait"]))
	var spawns: Array[String] = []
	for entry: String in String(args["enemies"]).split(",", false):
		var count: int = int(entry.get_slice(":", 1)) if ":" in entry else 1
		for i in count:
			spawns.append(entry.get_slice(":", 0))
	for index in spawns.size():
		var angle: float = TAU * index / spawns.size()
		manager.call("spawn_enemy", load("res://data/enemies/%s.tres" % spawns[index]), center + Vector2.from_angle(angle + 0.5) * (float(args["radius"]) + RING_STEP * (index % 3)))
	var elapsed: float = 0.0
	var shot: int = 0
	var times: Array[float] = SHOT_TIMES.duplicate()
	if args["shots"] != "":
		times.clear()
		for value: String in String(args["shots"]).split(",", false):
			times.append(float(value))
	while shot < times.size():
		await get_tree().process_frame
		elapsed += get_process_delta_time()
		if elapsed >= times[shot]:
			await RenderingServer.frame_post_draw
			get_viewport().get_texture().get_image().save_png("%s/%s_%d.png" % [args["out"], args["tag"], shot])
			shot += 1
	get_tree().quit()


func _shop_shot(arena: Node, player: Node, args: Dictionary) -> void:
	for id: String in String(args["items"]).split(",", false):
		GameState.add_item(load("res://data/items/%s.tres" % id))
	player.call("rebuild")
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().paused = true
	GameState.set_phase(GameState.Phase.SHOP)
	await _seconds(0.3)
	var ctx: ShopContext = ShopContext.from_run(player)
	var offers: PackedStringArray = String(args["offers"]).split(",", false)
	for index in offers.size():
		GameState.shop.place_offer(index, load("res://data/items/%s.tres" % offers[index]), null, 0, ctx)
	arena.get_node("ShopScreen").call("refresh")
	await _seconds(1.0)
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png("%s/%s_shop.png" % [args["out"], args["tag"]])
	get_tree().quit()


func _level_up_shot(args: Dictionary) -> void:
	GameState.level += 1
	GameState.pending_level_ups = 1
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().paused = true
	GameState.set_phase(GameState.Phase.LEVEL_UP)
	await _seconds(1.0)
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png("%s/%s_level_up.png" % [args["out"], args["tag"]])
	get_tree().quit()


func _seconds(value: float) -> void:
	var left: float = value
	while left > 0.0:
		await get_tree().process_frame
		left -= get_process_delta_time()
