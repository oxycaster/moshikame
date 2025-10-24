from turtle import Turtle

world = {
    "usagi": { "walk_speed" : 10},
    "kame": { "walk_speed" : 1},
}

if True:
    if True:
        kame = Turtle()
        kame_san = kame
        kame_speed = world["kame"]["walk_speed"]
        lower_than_kame = [name for name, info in world.items() if info.get("walk_speed") < kame_speed]
        assert len(lower_than_kame) == 0
