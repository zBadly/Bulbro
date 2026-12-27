extends GutTest
## Shop-Darstellung (Phase 16, #13): Heilrate des Heilstrahls, Spruch auf Item- und Begleiter-Karten, Namen unter
## besessenen Waffen, Hinweis bei leerer Item-Liste.

const HEILSTRAHL: WeaponData = preload("res://data/weapons/heilstrahl.tres")
const ISOLIERBAND: ItemData = preload("res://data/items/isolierband.tres")
const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")


func before_each() -> void:
	GameState.start_run(71)


func test_heal_weapon_shows_rate_per_second() -> void:
	var tier: WeaponTierStats = HEILSTRAHL.get_tier(1)
	var text: String = TextFormat.describe_weapon(HEILSTRAHL, 1)
	var rate: String = TextFormat.number(snappedf(tier.heal_on_hit_chance / tier.cooldown, 0.01))
	assert_true(text.contains(tr("WEAPON_HEAL") % [roundi(tier.heal_on_hit_chance * 100.0), rate]), text)


func test_item_cards_carry_their_lore() -> void:
	var screen: ShopScreen = ShopScreen.new()
	add_child_autofree(screen)
	var text: String = screen.call("_with_lore", ISOLIERBAND.get_description(), ISOLIERBAND.lore_text)
	assert_true(text.contains(tr(ISOLIERBAND.lore_text)), "Spruch auf der Karte")
	assert_eq(screen.call("_with_lore", "x", ""), "x", "ohne Spruch unverändert")


func test_inventory_shows_weapon_names_and_empty_items_hint() -> void:
	var player: Player = PLAYER_SCENE.instantiate()
	add_child_autofree(player)
	player.weapon_slots.add_weapon(HEILSTRAHL, 1)
	var screen: ShopScreen = ShopScreen.new()
	screen.player = player
	add_child_autofree(screen)
	screen.set("_ctx", ShopContext.from_run(player))
	var box: VBoxContainer = VBoxContainer.new()
	add_child_autofree(box)
	screen.call("_build_weapons", box)
	screen.call("_build_items", box)
	var texts: PackedStringArray = []
	for label: Node in box.find_children("*", "Label", true, false):
		texts.append((label as Label).text)
	assert_true(tr(HEILSTRAHL.name_key) in texts, "Waffenname sichtbar")
	assert_true(tr("SHOP_PETS_NONE") in texts, "Hinweis bei leerer Item-Liste")
