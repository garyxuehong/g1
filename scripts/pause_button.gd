extends Button

# HUD pause/play toggle (PAU-01). Icons are drawn in code, so no image assets.

const SIZE := 48

var _clock = null  # untyped: game_clock.gd
var _icon_pause: ImageTexture
var _icon_play: ImageTexture


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	text = ""
	custom_minimum_size = Vector2(SIZE, SIZE)
	expand_icon = true
	focus_mode = Control.FOCUS_NONE
	_icon_pause = _make_icon(false)
	_icon_play = _make_icon(true)
	_clock = get_node_or_null("../../GameClock")
	if _clock == null:
		push_error("PauseButton: GameClock not found")
		return
	pressed.connect(_on_pressed)
	_clock.pause_changed.connect(_on_pause_changed)
	_on_pause_changed(_clock.paused)


func _on_pressed() -> void:
	_clock.set_paused(not _clock.paused)


# Shows the action the button will take: play while paused, pause while running.
func _on_pause_changed(paused: bool) -> void:
	icon = _icon_play if paused else _icon_pause
	tooltip_text = "Play" if paused else "Pause"


func _make_icon(play: bool) -> ImageTexture:
	var img := Image.create(SIZE, SIZE, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	var white := Color.WHITE
	for y in SIZE:
		for x in SIZE:
			var on := false
			if play:
				# Right-pointing triangle: apex at x=38, base at x=14.
				on = x >= 14 and x <= 38 and absf(y - 24.0) <= (38.0 - x) * 14.0 / 24.0
			else:
				# Two bars.
				on = (x >= 13 and x <= 21 or x >= 27 and x <= 35) and y >= 12 and y <= 36
			if on:
				img.set_pixel(x, y, white)
	return ImageTexture.create_from_image(img)
