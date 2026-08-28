import pygame

pygame.init()

WIDTH = 600
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Крестики-нолики")

font = pygame.font.Font(None, 150)
small_font = pygame.font.Font(None, 50)

board = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]

player = "X"
game_over = False
winner = ""

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:

            x, y = event.pos

            col = x // 200
            row = y // 200

            if board[row][col] == "":
                board[row][col] = player

                # Проверяем победителя
                for i in range(3):

                    if (
                        board[i][0] == board[i][1] == board[i][2]
                        and board[i][0] != ""
                    ):
                        winner = board[i][0]
                        game_over = True

                    if (
                        board[0][i] == board[1][i] == board[2][i]
                        and board[0][i] != ""
                    ):
                        winner = board[0][i]
                        game_over = True

                if (
                    board[0][0] == board[1][1] == board[2][2]
                    and board[0][0] != ""
                ):
                    winner = board[0][0]
                    game_over = True

                if (
                    board[0][2] == board[1][1] == board[2][0]
                    and board[0][2] != ""
                ):
                    winner = board[0][2]
                    game_over = True

                # Ничья
                if not game_over:
                    full = True

                    for row_data in board:
                        if "" in row_data:
                            full = False

                    if full:
                        winner = "Ничья"
                        game_over = True

                # Меняем игрока
                if not game_over:
                    if player == "X":
                        player = "O"
                    else:
                        player = "X"

    screen.fill((30, 30, 30))

    # Линии
    pygame.draw.line(screen, (255, 255, 255), (200, 0), (200, 600), 5)
    pygame.draw.line(screen, (255, 255, 255), (400, 0), (400, 600), 5)

    pygame.draw.line(screen, (255, 255, 255), (0, 200), (600, 200), 5)
    pygame.draw.line(screen, (255, 255, 255), (0, 400), (600, 400), 5)

    # Крестики и нолики
    for row in range(3):
        for col in range(3):

            value = board[row][col]

            if value != "":
                text = font.render(
                    value,
                    True,
                    (255, 255, 255)
                )

                screen.blit(
                    text,
                    (
                        col * 200 + 55,
                        row * 200 + 25
                    )
                )

    # Сообщение о победе
    if game_over:

        if winner == "Ничья":
            message = "Ничья!"
        else:
            message = f"Победил {winner}!"

        text = small_font.render(
            message,
            True,
            (255, 200, 0)
        )

        screen.blit(text, (190, 20))

    pygame.display.update()

pygame.quit()
