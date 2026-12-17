import pygame
from resources import *
import os
import signal

WIDTH = 1280
HEIGHT = 720
CORNER_OPACITY = 0.25
BG = (25, 23, 26)
RED = (235, 111, 146)
BLUE = (156, 207, 216)
GREY = (31, 28, 46)
MUTED = (110, 106, 134)
WHITE = (224, 222, 244)
RED_CORNER = (
	int(RED[0] * CORNER_OPACITY + BG[0] * (1 - CORNER_OPACITY)),
	int(RED[1] * CORNER_OPACITY + BG[0] * (1 - CORNER_OPACITY)),
	int(RED[2] * CORNER_OPACITY + BG[0] * (1 - CORNER_OPACITY))
)
BLUE_CORNER = (
	int(BLUE[0] * CORNER_OPACITY + BG[0] * (1 - CORNER_OPACITY)),
	int(BLUE[1] * CORNER_OPACITY + BG[0] * (1 - CORNER_OPACITY)),
	int(BLUE[2] * CORNER_OPACITY + BG[0] * (1 - CORNER_OPACITY))
)

BOARD_PADDING = 20
BOARD_LEN = HEIGHT - 2 * BOARD_PADDING
SQUARE_SIZE = BOARD_LEN // 9
UI_FONT_SIZE = 32
UI_FONT_GAP = 8
CAPTION_FONT_SIZE = 12
MOVE_LOG = 15
FPS = 60


class GUIBoard:
	def __init__(self, board, bluename, redname):
		self.board = board
		self.bluename = bluename
		self.redname = redname

		pygame.init()
		pygame.font.init()
		self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
		pygame.display.set_caption("not transitive")
		self.clock = pygame.time.Clock()

		self.ui_font = pygame.font.Font("impl/assets/susemono.ttf", size=UI_FONT_SIZE)
		self.caption_font = pygame.font.Font("impl/assets/susemono.ttf", size=CAPTION_FONT_SIZE)
		self.piece_font = pygame.font.Font("impl/assets/noto.ttf", size=int(SQUARE_SIZE * 0.5))
		self.pieces = []
		for row_idx, row in enumerate(board):
			for col_idx, square in enumerate(row):
				if square != State.empty:
					side = 1 if square in (State.myScissors, State.myRock, State.myPaper) else -1
					self.pieces.append(GUIPiece(
						self.piece_font, side, square, (row_idx, col_idx)
					)) # relies on board being in blue player state at beginning of game...

		self.blue_surf = self.ui_font.render(bluename, True, BLUE)
		self.red_surf = self.ui_font.render(redname, True, RED)
		self.move_surfs = []

		self.win_text_added = False
		self.running = True

	def mainloop(self, move_queue, hang):
		while self.running:
			self.clock.tick(FPS)
			for event in pygame.event.get():
				if event.type == pygame.QUIT:
					self.running = False
				if event.type == pygame.KEYUP:
					if event.key == pygame.K_RETURN:
						try:
							hang.value = False
						except BrokenPipeError:
							pass

			while not move_queue.empty():
				src, dst = move_queue.get_nowait()
				self.play_move(src, dst)

			self.screen.fill(BG)
			for y in range(9):
				for x in range(9):
					top_left = get_screen_pos((y, x))
					if y == 0 and x == 8:
						pygame.draw.rect(self.screen, RED_CORNER,
							(top_left[0], top_left[1], SQUARE_SIZE, SQUARE_SIZE
						))
					elif y == 8 and x == 0:
						pygame.draw.rect(self.screen, BLUE_CORNER,
							(top_left[0], top_left[1], SQUARE_SIZE, SQUARE_SIZE
						))
					elif not (x + y) % 2:
						pygame.draw.rect(self.screen, GREY,
							(top_left[0], top_left[1], SQUARE_SIZE, SQUARE_SIZE
						))
					self.screen.blit(
						self.caption_font.render(
							f"{y}, {x}", True, MUTED
						), (top_left[0] + 2, top_left[1] + 2)
					)

			while len(self.move_surfs) > MOVE_LOG:
				self.move_surfs.pop(0)

			for move_idx, move_surf in enumerate(reversed(self.move_surfs)):
				self.screen.blit(move_surf, (HEIGHT, HEIGHT - (move_idx + 2) * (UI_FONT_SIZE + UI_FONT_GAP)))

			self.screen.blit(self.blue_surf, (HEIGHT, BOARD_PADDING))
			self.screen.blit(self.red_surf, (WIDTH - self.red_surf.get_width() - BOARD_PADDING, BOARD_PADDING))

			for piece in self.pieces:
				piece.update(self.screen)

			pygame.display.flip()

		parent_pid = os.getppid()
		if parent_pid > 1:
			os.kill(parent_pid, signal.SIGTERM)

	def play_move(self, src, dst):
		take_idx = None
		take_txt = ""

		for piece_idx, piece in enumerate(self.pieces):
			if piece.board_pos[0] == dst[0] and piece.board_pos[1] == dst[1]:
				take_idx = piece_idx
				take_txt = ", takes " + piece.piece_type
			if piece.board_pos[0] == src[0] and piece.board_pos[1] == src[1]:
				piece.move(dst)
				move_txt = piece.piece_type + " to " + f"{dst[0]}, {dst[1]}"
				move_colour = piece.colour

		if take_idx is not None:
			self.pieces.pop(take_idx)

		self.move_surfs.append(self.ui_font.render(move_txt + take_txt, True, move_colour))


class GUIPiece:
	def __init__(self, font, side, kind, board_pos):
		self.side = side # 1 for blue, -1 for red
		self.kind = kind # state

		if self.side == 1:
			self.colour = BLUE
		else:
			self.colour = RED

		match self.kind:
			case State.myScissors | State.opScissors:
				self.texture = font.render('✂️', True, self.colour)
				self.piece_type = "scissors"
			case State.myRock | State.opRock:
				self.texture = font.render('🗿', True, self.colour)
				self.piece_type = "rock"
			case State.myPaper | State.opPaper:
				self.texture = font.render('📄️', True, self.colour)
				self.piece_type = "paper"

		self.rect = self.texture.get_rect()

		self.board_pos = board_pos
		self.screen_pos = list(get_screen_pos(board_pos, True))
		self.screen_pos_des = self.screen_pos
		self.rect.center = self.screen_pos

	def update(self, surface):
		surface.blit(self.texture, self.rect)
		self.screen_pos[0] += (self.screen_pos_des[0] - self.screen_pos[0]) * 0.25
		self.screen_pos[1] += (self.screen_pos_des[1] - self.screen_pos[1]) * 0.25
		self.rect.center = self.screen_pos

	def move(self, dst):
		self.board_pos = dst
		self.screen_pos_des = list(get_screen_pos(self.board_pos, True))

def get_screen_pos(board_pos, center=False):
	return (BOARD_PADDING + SQUARE_SIZE * (board_pos[1] + 0.5 * center), BOARD_PADDING + SQUARE_SIZE * (board_pos[0] + 0.5 * center))

game_gui = None

def run_mainloop(board, bluename, redname, move_queue, hang):
	global game_gui
	game_gui = GUIBoard(board, bluename, redname)
	game_gui.mainloop(move_queue, hang)
