#BLACKS
RB1={
    "rep": "♜",
    "pos":(0,7),
    "per_pos": get_rook_pos((0,7))
}
RB2={
    "rep": "♜",
    "pos":(7,7),
    "per_pos": get_rook_pos((7,7))
}
KB1={
    "rep": "♞",
    "pos":(1,7),
    "per_pos": get_knight_pos((1,7))
}
KB2={
    "rep": "♞",
    "pos":(6,7),
    "per_pos": get_knight_pos((6,7))
}
BB1={
    "rep": "♝",
    "pos":(2,7),
    "per_pos": get_bishop_pos((2,7))
}
BB2={
    "rep": "♝",
    "pos":(5,7),
    "per_pos": get_bishop_pos((5,7))
}
PB1={
    "rep": "♟",
    "pos":(0,6),
    "per_pos": get_pawn_pos((0,6))
}
PB2={
    "rep": "♟",
    "pos":(1,6),
    "per_pos": get_pawn_pos((1,6))
}
PB3={
    "rep": "♟",
    "pos":(2,6),
    "per_pos": get_pawn_pos((2,6))
}
PB4={
    "rep": "♟",
    "pos":(3,6),
    "per_pos": get_pawn_pos((3,6))
}
PB5={
    "rep": "♟",
    "pos":(4,6),
    "per_pos": get_pawn_pos((4,6))
}
PB6={
    "rep": "♟",
    "pos":(5,6),
    "per_pos": get_pawn_pos((5,6))
}
PB7={
    "rep": "♟",
    "pos":(6,6),
    "per_pos": get_pawn_pos((6,6))
}
PB8={
    "rep": "♟",
    "pos":(7,6),
    "per_pos": get_pawn_pos((7,6))
}
QB={
    "rep": "♛",
    "pos":(3,7),
    "per_pos": get_queen_pos((3,7))
}
KGB={
    "rep": "♚",
    "pos":(4,7),
    "per_pos": get_king_pos((4,7))
}

#WHITES
RW1={
    "rep": "♜",
    "pos":(0,0),
    "per_pos": get_rook_pos((0,0))
}
RW2={
    "rep": "♜",
    "pos":(7,0),
    "per_pos": get_rook_pos((7,0))
}
KW1={
    "rep": "♞",
    "pos":(1,0),
    "per_pos": get_knight_pos((1,0))
}
KW2={
    "rep": "♞",
    "pos":(6,0),
    "per_pos": get_knight_pos((6,0))
}
BW1={
    "rep": "♝",
    "pos":(2,0),
    "per_pos": get_bishop_pos((2,0))
}
BW2={
    "rep": "♝",
    "pos":(5,0),
    "per_pos": get_bishop_pos((5,0))
}
PW1={
    "rep": "♟",
    "pos":(0,1),
    "per_pos": get_pawn_pos((0,0))
}
PW2={
    "rep": "♟",
    "pos":(1,1),
    "per_pos": get_pawn_pos((1,0))
}
PW3={
    "rep": "♟",
    "pos":(2,1),
    "per_pos": get_pawn_pos((2,0))
}
PW4={
    "rep": "♟",
    "pos":(3,1),
    "per_pos": get_pawn_pos((3,0))
}
PW5={
    "rep": "♟",
    "pos":(4,1),
    "per_pos": get_pawn_pos((4,0))
}
PW6={
    "rep": "♟",
    "pos":(5,1),
    "per_pos": get_pawn_pos((5,0))
}
PW7={
    "rep": "♟",
    "pos":(6,1),
    "per_pos": get_pawn_pos((6,0))
}
PW8={
    "rep": "♟",
    "pos":(7,1),
    "per_pos": get_pawn_pos((7,0))
}
QW={
    "rep": "♛",
    "pos":(3,0),
    "per_pos": get_queen_pos((3,0))
}
KGW={
    "rep": "♚",
    "pos":(4,0),
    "per_pos": get_king_pos((4,0))
}


game_board=[
    [RB1["rep"], KB1["rep"], BB1["rep"], QB["rep"], KGB["rep"], BB2["rep"], KB2["rep"], RB2["rep"]],
    [PB1["rep"], PB2["rep"], PB3["rep"], PB4["rep"], PB5["rep"], PB6["rep"], PB7["rep"], PB8["rep"]],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [PW1["rep"], PW2["rep"], PW3["rep"], PW4["rep"], PW5["rep"], PW6["rep"], PW7["rep"], PW8["rep"]],
    [RW1["rep"], KW1["rep"], BW1["rep"], QW["rep"], KGW["rep"], BW2["rep"], KW2["rep"], RW2["rep"]]
]
Turn=0 #NOTE: 0=WHITE, 1=BLACK
