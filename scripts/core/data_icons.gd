class_name DataIcons
## Bild einer Daten-Resource für Listen (Statistik, Run-Historie, Admin-Menü), immer aus der Resource selbst.
## Gesperrte Einträge erscheinen als schwarze Silhouette wie im Lexikon.

const LIST_ICON_SIZE: int = 30
const LOCKED_COLOR: Color = Color("#000000")


## Charakter: Porträt, Item und Achievement: Icon, sonst die Textur (Waffe, Begleiter, Gegner, Turm).
static func of(data: Resource) -> Texture2D:
	if data == null:
		return null
	if data is CharacterData:
		return (data as CharacterData).get_portrait()
	if data is ItemData:
		return (data as ItemData).icon
	if data is AchievementData:
		return (data as AchievementData).icon
	return data.get("texture") as Texture2D


## BBCode-Bild mit folgendem Leerzeichen für Tabellenzellen; leer, wenn es kein Bild gibt.
static func bbcode(texture: Texture2D, locked: bool = false, size: int = LIST_ICON_SIZE) -> String:
	if texture == null or texture.resource_path.is_empty():
		return ""
	var tint: String = " color=#%s" % LOCKED_COLOR.to_html(false) if locked else ""
	return "[img=%dx%d%s]%s[/img] " % [size, size, tint, texture.resource_path]


## Bild der Resource als BBCode (siehe `bbcode`).
static func bbcode_of(data: Resource, locked: bool = false, size: int = LIST_ICON_SIZE) -> String:
	return bbcode(of(data), locked, size)
