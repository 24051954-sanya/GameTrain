#BLACKS
RB1={
    "rep": "♜",
    "pos":(0,7),
    "per_pos": get_rook_pos(RB1["pos"])
}
RB2={
    "rep": "♜",
    "pos":(7,7),
    "per_pos": get_rook_pos(RB2["pos"])
}
KB1={
    "rep": "♞",
    "pos":(1,7),
    "per_pos": get_knight_pos(KB1["pos"])
}
KB2={
    "rep": "♞",
    "pos":(6,7),
    "per_pos": get_knight_pos(KB1["pos"])
}
BB1={
    "rep": "♝",
    "pos":(2,7),
    "per_pos": get_bishop_pos(BB1["pos"])
}
BB2={
    "rep": "♝",
    "pos":(5,7),
    "per_pos": get_bishop_pos(BB1["pos"])
}
PB1={
    "rep": "♟",
    "pos":(0,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB2={
    "rep": "♟",
    "pos":(1,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB3={
    "rep": "♟",
    "pos":(2,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB4={
    "rep": "♟",
    "pos":(3,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB5={
    "rep": "♟",
    "pos":(4,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB6={
    "rep": "♟",
    "pos":(5,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB7={
    "rep": "♟",
    "pos":(6,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PB8={
    "rep": "♟",
    "pos":(7,6),
    "per_pos": get_pawn_pos(PB1["pos"])
}
QB={
    "rep": "♛",
    "pos":(3,7),
    "per_pos": get_queen_pos(QW["pos"])
}
KGB={
    "rep": "♚",
    "pos":(4,7),
    "per_pos": get_king_pos(KW["pos"])
}

#WHITES
RW1={
    "rep": "♜",
    "pos":(0,0),
    "per_pos": get_rook_pos(RB1["pos"])
}
RW2={
    "rep": "♜",
    "pos":(7,0),
    "per_pos": get_rook_pos(RB2["pos"])
}
KW1={
    "rep": "♞",
    "pos":(1,0),
    "per_pos": get_knight_pos(KB1["pos"])
}
KW2={
    "rep": "♞",
    "pos":(6,0),
    "per_pos": get_knight_pos(KB1["pos"])
}
BW1={
    "rep": "♝",
    "pos":(2,0),
    "per_pos": get_bishop_pos(BB1["pos"])
}
BW2={
    "rep": "♝",
    "pos":(5,0),
    "per_pos": get_bishop_pos(BB1["pos"])
}
PW1={
    "rep": "♟",
    "pos":(0,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW2={
    "rep": "♟",
    "pos":(1,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW3={
    "rep": "♟",
    "pos":(2,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW4={
    "rep": "♟",
    "pos":(3,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW5={
    "rep": "♟",
    "pos":(4,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW6={
    "rep": "♟",
    "pos":(5,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW7={
    "rep": "♟",
    "pos":(6,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
PW8={
    "rep": "♟",
    "pos":(7,0),
    "per_pos": get_pawn_pos(PB1["pos"])
}
QW={
    "rep": "♛",
    "pos":(3,0),
    "per_pos": get_queen_pos(QW["pos"])
}
KGW={
    "rep": "♚",
    "pos":(4,0),
    "per_pos": get_king_pos(KW["pos"])
}

emp="empty"
game_board=[
    [RB1["rep"], KB1["rep"], BB1["rep"], QB["rep"], KGB["rep"], BB2["rep"], KB2["rep"], RB2["rep"]],
    [PB1["rep"], PB2["rep"], PB3["rep"], PB4["rep"], PB5["rep"], PB6["rep"], PB7["rep"], PB8["rep"]],
    [emp, emp, emp, emp, emp, emp, emp, emp],
    [emp, emp, emp, emp, emp, emp, emp, emp],
    [emp, emp, emp, emp, emp, emp, emp, emp],
    [emp, emp, emp, emp, emp, emp, emp, emp],
    [PW1["rep"], PW2["rep"], PW3["rep"], PW4["rep"], PW5["rep"], PW6["rep"], PW7["rep"], PW8["rep"]],
    [RW1["rep"], KW1["rep"], BW1["rep"], QW["rep"], KGW["rep"], BW2["rep"], KW2["rep"], RW2["rep"]]
]
Turn=0 #NOTE: 0=WHITE, 1=BLACK
