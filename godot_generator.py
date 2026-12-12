from pathlib import Path
import json

PROJECT = """; NEXORA AI generated Godot project
config_version=5

[application]
config/name="NEXORA Adventure"
run/main_scene="res://Main.tscn"

[display]
window/size/viewport_width=960
window/size/viewport_height=540
window/stretch/mode="canvas_items"

[rendering]
renderer/rendering_method="gl_compatibility"
"""
SCENE = """[gd_scene load_steps=2 format=3]

[ext_resource type="Script" path="res://main.gd" id="1"]

[node name="Main" type="Node2D"]
script = ExtResource("1")
"""
SCRIPT = r"""extends Node2D

var player: CharacterBody2D
var gravity := 1100.0
var speed := 300.0
var jump_velocity := -480.0

func _ready():
    RenderingServer.set_default_clear_color(Color("#10182b"))
    _make_platform(Vector2(480, 500), Vector2(960, 80))
    _make_platform(Vector2(250, 390), Vector2(220, 24))
    _make_platform(Vector2(570, 300), Vector2(220, 24))
    _make_platform(Vector2(820, 210), Vector2(180, 24))
    player = CharacterBody2D.new()
    player.position = Vector2(90, 420)
    var shape = CollisionShape2D.new()
    var capsule = CapsuleShape2D.new()
    capsule.radius = 17
    capsule.height = 54
    shape.shape = capsule
    player.add_child(shape)
    var visual = ColorRect.new()
    visual.color = Color("#38d9ff")
    visual.size = Vector2(34, 54)
    visual.position = Vector2(-17, -27)
    player.add_child(visual)
    add_child(player)
    var label = Label.new()
    label.text = "NEXORA ADVENTURE | Move: A/D or arrows | Jump: Space"
    label.position = Vector2(18, 16)
    label.add_theme_color_override("font_color", Color.WHITE)
    add_child(label)

func _make_platform(pos: Vector2, dimensions: Vector2):
    var body = StaticBody2D.new()
    body.position = pos
    var collision = CollisionShape2D.new()
    var rect_shape = RectangleShape2D.new()
    rect_shape.size = dimensions
    collision.shape = rect_shape
    body.add_child(collision)
    var visual = ColorRect.new()
    visual.color = Color("#344e79")
    visual.size = dimensions
    visual.position = -dimensions / 2
    body.add_child(visual)
    add_child(body)

func _physics_process(delta):
    if player == null:
        return
    var direction = Input.get_axis("ui_left", "ui_right")
    player.velocity.x = direction * speed
    if not player.is_on_floor():
        player.velocity.y += gravity * delta
    elif Input.is_action_just_pressed("ui_accept"):
        player.velocity.y = jump_velocity
    player.move_and_slide()
"""
def create_godot_game(project_dir: Path, design: dict):
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "project.godot").write_text(PROJECT, encoding="utf-8")
    (project_dir / "Main.tscn").write_text(SCENE, encoding="utf-8")
    (project_dir / "main.gd").write_text(SCRIPT, encoding="utf-8")
    (project_dir / "design.json").write_text(json.dumps(design, indent=2), encoding="utf-8")
    (project_dir / "export_presets.cfg.example").write_text(
        "; Configure Android export in Godot and save the preset as export_presets.cfg.\n",
        encoding="utf-8"
    )
