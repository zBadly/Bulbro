class_name LevelUpScreen
extends FlowScreen
## Ein Bildschirm pro Level-up: 4 Upgrade-Karten, Reroll gegen Funken, garantierte Seltenheit auf Level 5/10/15/20/25+.

const RARITY: RarityConfig = preload("res://data/config/rarity_config.tres")
const SHOP: ShopConfig = preload("res://data/config/shop_config.tres")
const UPGRADE_CATEGORY: String = "upgrades"
## Kompaktere Karten als im Shop: Icon, Name, Tier, Zuwachs und Vorschau "aktuell » neu".
const CARD_HEIGHT: float = 380.0
const PREVIEW_LABEL_COLOR: String = "#C9C3D6"

var _level: int = 0
var _rerolls: int = 0
## Schon gewählte Level-ups dieses Wellenendes (Anzeige "2/3").
var _chosen: int = 0


func open() -> void:
	_level = GameState.level_being_upgraded()
	_rerolls = 0
	_build()
	show()


## Nummer dieser Auswahl und Zahl aller Level-ups dieses Wellenendes.
func batch_position() -> Vector2i:
	return Vector2i(_chosen + 1, _chosen + GameState.pending_level_ups)


func _build() -> void:
	_clear()
	var position: Vector2i = batch_position()
	if position.y > 1:
		_add_title(tr("LEVEL_UP_TITLE_BATCH") % [_level, position.x, position.y])
	else:
		_add_title(tr("LEVEL_UP_TITLE") % _level)
	_add_title(tr("SPARKS_AVAILABLE") % GameState.sparks, SUBTITLE_SIZE, UiStyle.SPARK_COLOR)
	var row: HBoxContainer = _add_row()
	var first: Button = null
	var rng: RandomNumberGenerator = GameState.rng
	var luck: float = player.stats.get_stat(Stats.LUCK)
	var min_tier: int = Rarity.guaranteed_tier(_level, RARITY)
	for upgrade: UpgradeData in Loot.pick_upgrades(_all_upgrades(), SHOP.upgrade_card_count, rng):
		var tier: int = maxi(min_tier, Rarity.roll_tier(_level, luck, RARITY, rng.randf()))
		var mod: StatModifier = upgrade.modifier_for_tier(tier)
		var card: OfferCard = OfferCard.new()
		card.custom_minimum_size = Vector2(OfferCard.CARD_SIZE.x, CARD_HEIGHT)
		var description: String = TextFormat.modifier_line(mod) + "\n\n" + preview_line(mod)
		card.configure(upgrade.icon, tr(Stats.label_key(upgrade.stat)), tier, description)
		var button: Button = card.add_action(tr("CHOOSE"), _on_choose.bind(mod))
		if first == null:
			first = button
		row.add_child(card)

	var price: int = _reroll_price()
	var reroll: Button = UiStyle.make_button(tr("REROLL") % price, OfferCard.BUTTON_SIZE)
	reroll.disabled = price > GameState.sparks
	reroll.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	reroll.pressed.connect(_on_reroll)
	_content.add_child(reroll)
	_focus_later(first)


## "Aktuell: 3 » 5" (neuer Wert grün oder rot) für die Karte.
func preview_line(mod: StatModifier) -> String:
	var before: float = player.stats.get_stat(mod.stat)
	var after: float = player.stats.get_stat_with(mod.stat, [mod])
	return "[color=%s]%s[/color] %s%s%s" % [PREVIEW_LABEL_COLOR, tr("LEVEL_UP_CURRENT"), TextFormat.stat_value(mod.stat, before),
		StatPanel.ARROW, TextFormat.colored(TextFormat.stat_value(mod.stat, after), TextFormat.is_good(mod.stat, after - before))]


func _all_upgrades() -> Array[UpgradeData]:
	var result: Array[UpgradeData] = []
	for res: Resource in DataRegistry.get_all(UPGRADE_CATEGORY):
		result.append(res as UpgradeData)
	return result


func _reroll_price() -> int:
	return Economy.reroll_price(GameState.current_wave, _rerolls, SHOP.reroll_increment_factor,
		player.stats.get_stat(Stats.REROLL_PRICE_PCT))


func _on_reroll() -> void:
	if not GameState.spend(_reroll_price()):
		return
	AudioManager.play(&"reroll")
	_rerolls += 1
	GameState.run_stats.rerolls += 1
	_build.call_deferred()


func _on_choose(mod: StatModifier) -> void:
	AudioManager.play(&"ui_click")
	player.add_run_modifier(mod)
	_chosen = 0 if GameState.pending_level_ups <= 1 else _chosen + 1
	GameState.finish_level_up.call_deferred()
