import pygame
Francelogo=pygame.image.load("image.jpeg")
Francelogo=pygame.transform.scale(Francelogo,(500,300))
pygame.init()
questions = ["What is the capital of france?",]
answers = [["paris","france","FAILURE","F"]]
correctstuff = [0]
screen=pygame.display.set_mode((1000,1000))
font= pygame.font.Font("ghost.otf",67)
Run=True
qtrack=0
blue = pygame.Rect (0,500,500,243)
green = pygame.Rect (500,743,5000,743)
red = pygame.Rect (0,743,500,743)
orange = pygame.Rect (500,500,500,243)
while Run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Run = False
    screen.fill("black")

    pygame.draw.rect(screen,"blue", blue)

    pygame.draw.rect(screen,"grey", [0,500,5000,1])

    pygame.draw.rect(screen,"orange", orange)
    pygame.draw.rect(screen,"red", red)
    pygame.draw.rect(screen,"green", green)
    question=font.render(questions[0],1,"white")
    screen.blit(question,(24,25))
    answer=font.render(answers[0][0],1,"White")
    screen.blit(answer,(167,600))

    answer=font.render(answers[0][1],1,"White")
    screen.blit(answer,(667,600))

    answer=font.render(answers[0][2],1,"White")
    screen.blit(answer,(167,800))

    answer=font.render(answers[0][3],1,"White")
    screen.blit(answer,(667,800))

    screen.blit(Francelogo,(270,167))

    pygame.display.flip()
pygame.quit()