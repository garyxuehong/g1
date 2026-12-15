extends SceneTree

# Headless: godot --headless -s res://tests/test_game_clock.gd
# Covers CLK-01 (pause idempotent, delta 0 while paused) and CLK-02 (clamp).

const GameClock := preload("res://scripts/game_clock.gd")

var _failures := 0


func _init() -> void:
	var clock: Node = GameClock.new()
	clock._ready()
	var signals := []
	clock.pause_changed.connect(func(p: bool) -> void: signals.append(p))

	clock._process(0.016)
	_check(is_equal_approx(clock.delta, 0.016), "delta passes through")

	clock._process(5.0)
	_check(is_equal_approx(clock.delta, GameClock.MAX_STEP), "delta clamped to MAX_STEP")

	clock.set_paused(true)
	clock.set_paused(true)
	_check(signals == [true], "repeat pause emits once")
	clock._process(0.016)
	_check(clock.delta == 0.0, "delta is 0 while paused")

	clock.set_paused(false)
	_check(signals == [true, false], "unpause emits")
	clock._process(0.016)
	_check(is_equal_approx(clock.delta, 0.016), "delta resumes after unpause")

	clock.free()
	print("FAILURES: %d" % _failures)
	quit(1 if _failures > 0 else 0)


func _check(ok: bool, label: String) -> void:
	if not ok:
		_failures += 1
		printerr("FAIL: ", label)
