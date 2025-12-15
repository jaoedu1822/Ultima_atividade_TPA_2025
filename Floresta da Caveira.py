
import random

vida = 100
bateria = 100
nome = ""


def reset_game():
    global vida, bateria, itens
    vida = 100
    bateria = 100
    itens = {
        "corda": False,
        "revolver": False,
        "rifle": False,
        "Chave_carro": False,
        "Chave_fenda": False,
        "Picareta": False,
        "Lanterna": False,
        "Facão": False,
        "Desodorante": False,
        "isqueiro": False
    }


def dano(qtd):
    global vida
    vida -= qtd
    if vida < 0:
        vida = 0
    print(f"Você recebeu {qtd} de dano. Vida atual: {vida}")

    if vida == 0:
        print("Você morreu")
        print("Deseja jogar novamente? s/n")
        escolha = input().strip().lower()
        if escolha == "s":
            introducao()
        else:
            print("ok.")




def Battery(qtd):
    global bateria
    bateria -= qtd
    if bateria < 0:
        bateria = 0
    print(f"A bateria da lanterna está sendo gastada... Você perdeu {qtd}. Bateria restante: {bateria}")

    if bateria == 0:
        print("Sua bateria acabou. No escuro da mina você fica totalmente vulnerável e você acaba não durando muito.")
        dano(100)


def caminhoEsquerda():
    global nome, itens
    
    print("CAMINHO ESQUERDA - A TRILHA SOMBRIA")
    
    print("\nVocê escolheu uma trilha escura, com um barulho perturbador")
    print("Enquanto andava, percebeu que uma criatura estava te seguindo e quando você olha pra ela, ela começa a correr na sua direção. O que fazer?")
    print("\n1- Lutar")
    print("2- Fugir")
    print("3- Se esconder")
    
    try:
        alternativa = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return

    if alternativa == 1:
        print("\nA criatura é maior que você e esmaga seu crânio facilmente.")
        print("\n[GAME OVER]")
        dano(100)

    elif alternativa == 2:
        print("\nVocê é mais rápido que a criatura e consegue fugir!")
        print("Quando você se acalma, vai para outra parte da floresta e despista a criatura.")
        print("\nVocê encontra uma fogueira abandonada. Há restos mortais de um alpinista.")
        print("Seus pertences estão à vista: um revólver enferrujado e uma corda desgastada.")
        print("\n1- Pegar os pertences")
        print("2- Não pegar")
        print("3- Examinar melhor o corpo antes de decidir")
        
        try:
            resposta = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return

        if resposta == 1:
            itens["revolver"] = True
            itens["corda"] = True
            print(f"\n{nome}, você pegou um revólver com três munições e uma corda!")
            print("Você também encontra um bilhete no bolso do alpinista...")
            print("\n'Se você está lendo isso, já é tarde demais para mim.'")
            print("'Não confie nas sombras. Elas observam. Elas esperam.'")
            print("'A saída está ao norte, mas cuidado com a ponte.'")
            encontro_com_criatura_armado()
            
        elif resposta == 2:
            print("\nVocê decide não pegar nada e continua caminhando.")
            encontro_com_criatura_desarmado()
            
        else:
            print("\nVocê examina o corpo cuidadosamente...")
            print("Além do revólver e da corda, você encontra um mapa antigo e uma bússola!")
            itens["revolver"] = True
            itens["corda"] = True
            itens["mapa_antigo"] = True
            itens["bussola"] = True
            print(f"\n{nome} coletou: Revólver (3 munições), Corda, Mapa Antigo, Bússola")
            print("\nO mapa mostra três possíveis rotas de fuga:")
            print("- Norte: Ponte sobre rio")
            print("- Leste: Sistema de cavernas")
            print("- Oeste: Vila abandonada")
            rota_com_mapa()

    elif alternativa == 3:
        print("\nVocê escala uma árvore para se esconder, mas a criatura sente seu cheiro.")
        print("Ela começa a subir atrás de você...")
        print("\n1- Subir mais alto")
        print("2- Pular para outra árvore")
        print("3- Descer e enfrentar")
        
        try:
            acao = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return
            
        if acao == 1:
            print("\nO galho quebra sob seu peso. Você cai e a criatura te alcança.")
            print("\n[GAME OVER]")
            dano(100)
        elif acao == 2:
            chance = random.randint(1, 100)
            if chance >= 40:
                print("\nVocê consegue pular! A criatura não consegue te seguir.")
                print("Você se move de árvore em árvore até encontrar um riacho.")
                encontro_riacho()
            else:
                print("\nVocê erra o pulo e cai. A criatura te pega em pleno ar.")
                print("\n[GAME OVER]")
                dano(100)
        else:
            print("\nVocê desce rapidamente e encara a criatura.")
            print("Ela parece surpresa com sua coragem e hesita por um momento...")
            print("Mas então avança com fúria redobrada!")
            print("\n[GAME OVER]")
            dano(100)
    
    elif alternativa == 4:
        print("\nVocê levanta as mãos em sinal de paz e tenta falar com a criatura.")
        print("Ela para abruptamente, inclinando a cabeça, confusa.")
        print("\nPor um breve momento, você vê algo em seus olhos... Inteligência?")
        print("\nA criatura aponta para a esquerda e emite um som gutural.")
        print("Será que ela está... te ajudando?")
        print("\n1- Seguir a direção que ela apontou")
        print("2- Ignorar e ir em outra direção")
        print("3- Tentar se aproximar dela")
        
        try:
            escolha_comunicacao = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return
            
        if escolha_comunicacao == 1:
            print("\nVocê segue na direção indicada pela criatura.")
            print("Ela te acompanha à distância, como um guarda.")
            print("Após alguns minutos, você encontra uma clareira com uma cabana antiga.")
            encontro_cabana_misteriosa()
        elif escolha_comunicacao == 2:
            print("\nVocê ignora a criatura e vai em outra direção.")
            print("Ela rosna, frustrada, e desaparece nas sombras.")
            print("Você continua sozinho pela floresta...")
            print("Mas algo te diz que cometeu um erro...")
            encontro_com_criatura_desarmado()
        else:
            print("\nVocê dá um passo em direção à criatura.")
            print("Ela recua imediatamente, rosnando baixo.")
            print("Você percebe marcas de correntes em seu pescoço... Será que ela foi prisioneira?")
            print("\nA criatura vira e some na floresta, deixando você sozinho.")
            encontro_riacho()


def encontro_com_criatura_armado():
    global nome, itens
    print("Mais tarde, você encontra a criatura novamente!")
    print("Ela começa a correr atrás de você com sede de vingança.")
    print("\n1- Usar revólver contra a criatura")
    print("2- Correr")
    print("3- Usar a corda para criar uma armadilha")
    
    try:
        resposta = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return

    if resposta == 1:
        print("\nVocê atira na criatura!")
        chance = random.randint(1, 100)
        if chance >= 40:
            print("O tiro acerta! A criatura fica atordoada temporariamente.")
            print("Você ganha distância e vê uma colina à frente.")
            print("\nVocê usa a corda para subir. Finalmente despistou a criatura!")
            print("Lá em cima, você encontra a saída da floresta.")
            print(f"VITÓRIA! Parabéns {nome}, você escapou!")
        else:
            print("O tiro erra! A criatura fica ainda mais furiosa!")
            print("Ela avança e te derruba. Você ainda tem 2 balas...")
            print("\n1- Atirar novamente (à queima-roupa)")
            print("2- Usar a corda para estrangular")
            
            try:
                ultima_chance = int(input("\nSua escolha: "))
            except:
                print("Entrada inválida.")
                return
                
            if ultima_chance == 1:
                print("\nVocê atira à queima-roupa! A criatura morre instantaneamente.")
                print("Você se levanta, ferido mas vivo.")
                dano(40)
                print("\nVocê encontra uma trilha e consegue sair da floresta.")
                print(f"Parabéns {nome}, você sobreviveu!")
            else:
                print("\nVocê tenta usar a corda, mas a criatura é forte demais.")
                print("\n[GAME OVER]")
                dano(100)
                
    elif resposta == 2:
        print("\nVocê corre com todas as suas forças!")
        print("Dessa vez a criatura estava mais faminta e rápida.")
        print("\n[GAME OVER]")
        dano(100)
        
    else:
        print("\nVocê rapidamente amarra a corda entre duas árvores!")
        chance = random.randint(1, 100)
        if chance >= 50:
            print("A criatura tropeça na armadilha e cai!")
            print("Você aproveita para atirar com o revólver!")
            print("O tiro acerta em cheio! A criatura fica imobilizada.")
            print(f"\n{nome} usou estratégia e venceu!")
            print("Você encontra a saída da floresta logo à frente.")
            print(f"VITÓRIA ESTRATÉGICA! Parabéns {nome}!")
        else:
            print("A criatura vê a armadilha e pula por cima!")
            print("Ela te pega desprevenido...")
            print("\n[GAME OVER]")
            dano(100)


def encontro_com_criatura_desarmado():
    global nome
    print("Você continua caminhando sem armas...")
    print("De repente, a criatura aparece bloqueando seu caminho!")
    print("\n1- Tentar negociar")
    print("2- Procurar algo ao redor para usar como arma")
    print("3- Fingir-se de morto")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nVocê tenta falar com a criatura, mas ela não entende.")
        print("Ela avança e te captura.")
        print("\n[GAME OVER]")
        dano(100)
    elif acao == 2:
        print("\nVocê encontra um galho grosso no chão!")
        chance = random.randint(1, 100)
        if chance >= 70:
            print("Você acerta a criatura na cabeça! Ela recua, atordoada.")
            print("Você aproveita para fugir e encontra uma caverna para se esconder.")
            encontro_caverna()
        else:
            print("O galho quebra no primeiro golpe. A criatura te ataca.")
            print("\n[GAME OVER]")
            dano(100)
    else:
        print("\nVocê se joga no chão e fica imóvel...")
        print("A criatura se aproxima, cheira você...")
        chance = random.randint(1, 100)
        if chance >= 60:
            print("Ela perde o interesse e vai embora!")
            print("Você espera alguns minutos e continua sua jornada.")
            encontro_riacho()
        else:
            print("Ela percebe que você está fingindo e te arrasta.")
            print("\n[GAME OVER]")
            dano(100)


def rota_com_mapa():
    global nome, itens
    print("ESCOLHA SUA ROTA")
    print("\nCom o mapa em mãos, você pode escolher seu destino:")
    print("\n1- Norte: Ponte sobre rio (caminho mais rápido, mas perigoso)")
    print("2- Leste: Sistema de cavernas (caminho mais seguro, mas longo)")
    print("3- Oeste: Vila abandonada (caminho misterioso)")
    
    try:
        rota = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if rota == 1:
        rota_ponte()
    elif rota == 2:
        rota_cavernas()
    else:
        rota_vila()


def rota_ponte():
    global nome, itens
    print("ROTA NORTE - A PONTE")
    print("\nVocê segue para o norte e encontra uma ponte de madeira velha.")
    print("O rio abaixo é turbulento e profundo.")
    print("A ponte range sob seus pés...")
    
    if itens["corda"]:
        print("\nVocê tem uma corda! Você pode usá-la como segurança.")
        print("\n1- Amarrar a corda e atravessar com segurança")
        print("2- Atravessar sem a corda (mais rápido)")
        
        try:
            escolha = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return
            
        if escolha == 1:
            print("\nVocê amarra a corda e começa a atravessar...")
            print("A ponte começa a quebrar! Mas a corda te segura!")
            print("Você consegue se puxar para o outro lado!")
            print(f"\n{nome} sobreviveu graças à preparação!")
            print(f"VITÓRIA! Você escapou da floresta!")
        else:
            chance = random.randint(1, 100)
            if chance >= 50:
                print("\nVocê atravessa rapidamente! A ponte desaba atrás de você!")
                print("Por pouco! Mas você está a salvo!")
                print(f"VITÓRIA! {nome} escapou por pouco!")
            else:
                print("\nA ponte desaba com você em cima!")
                print("Você cai no rio turbulento...")
                print("\n[GAME OVER]")
                dano(100)
    else:
        print("\nSem corda, você não tem opção senão atravessar com cuidado...")
        chance = random.randint(1, 100)
        if chance >= 65:
            print("\nVocê atravessa devagar e consegue! A ponte range mas aguenta!")
            print(f"VITÓRIA! {nome} foi corajoso e venceu!")
        else:
            print("\nA ponte quebra no meio! Você cai no rio!")
            print("\n[GAME OVER]")
            dano(100)


def rota_cavernas():
    global nome
    print("ROTA LESTE - AS CAVERNAS")
    print("\nVocê entra no sistema de cavernas...")
    print("É escuro, úmido e claustrofóbico.")
    print("Você ouve goteiras e... algo se movendo?")
    print("\n1- Acender uma fogueira para iluminar")
    print("2- Seguir no escuro usando as paredes como guia")
    print("3- Gritar para testar o eco")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nA luz revela pinturas antigas nas paredes...")
        print("Elas mostram um caminho! Você segue as pinturas.")
        print("Após horas caminhando, você vê luz natural!")
        print("É a saída!")
        print(f"VITÓRIA! {nome} usou sabedoria e escapou!")
    elif acao == 2:
        print("\nVocê segue no escuro, tocando as paredes...")
        chance = random.randint(1, 100)
        if chance >= 55:
            print("Você sente uma brisa! Segue ela e encontra a saída!")
            print(f"VITÓRIA! {nome} confiou nos instintos!")
        else:
            print("Você se perde no labirinto de túneis...")
            print("Sua lanterna apaga... Você nunca mais encontra a saída.")
            print("\n[GAME OVER]")
            dano(100)
    else:
        print("\nSeu grito ecoa pelas cavernas...")
        print("E desperta algo que estava dormindo...")
        print("Você ouve rugidos se aproximando de todas as direções!")
        print("\n[GAME OVER]")
        dano(100)


def rota_vila():
    global nome, itens
    print("ROTA OESTE - A VILA ABANDONADA")
    print("\nVocê chega a uma vila coberta de névoa...")
    print("As casas estão vazias, portas balançam ao vento.")
    print("Você sente que está sendo observado...")
    print("A vila parece ter sido abandonada há décadas.")
    print("\n1- Explorar a igreja no centro")
    print("2- Procurar suprimentos nas casas")
    print("3- Verificar o cemitério nos fundos")
    
    try:
        escolha = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if escolha == 1:
        explorar_igreja()
    elif escolha == 2:
        explorar_casas()
    else:
        explorar_cemiterio()


def explorar_igreja():
    global nome, itens
    print("A IGREJA ABANDONADA")
    print("\nVocê entra na igreja...")
    print("Há velas acesas... Alguém esteve aqui recentemente.")
    print("No altar, você encontra um livro antigo coberto de símbolos estranhos.")
    print("As páginas falam sobre uma 'entidade protetora' da vila.")
    print("\n1- Ler o livro em voz alta")
    print("2- Pegar o livro e sair")
    print("3- Explorar os fundos da igreja")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nVocê começa a ler o ritual em voz alta...")
        print("As velas tremeluzem violentamente!")
        print("Uma presença começa a se manifestar no altar...")
        print("\n1- Continuar lendo")
        print("2- Parar e sair correndo")
        
        try:
            continuar = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return
            
        if continuar == 1:
            chance = random.randint(1, 100)
            if chance >= 50:
                print("\nUma luz dourada envolve você!")
                print("A entidade aparece - é um espírito guardião!")
                print("'Você tem um coração puro. Eu te guiarei.'")
                print("\nO espírito abre um portal de luz que te leva diretamente para fora da floresta!")
                print(f"FINAL MÍSTICO! {nome} foi abençoado!")
            else:
                print("\nVocê pronunciou as palavras erradas!")
                print("A entidade se manifesta como uma sombra furiosa!")
                print("'VOCÊ PROFANOU ESTE LUGAR SAGRADO!'")
                print("\n[GAME OVER]")
                dano(100)
        else:
            print("\nVocê sai correndo da igreja!")
            print("A névoa parece mais densa agora...")
            encontro_vila_noite()
    elif acao == 2:
        print("\nVocê pega o livro e sai da igreja.")
        print("Mas ao tocar no livro, você sente uma sensação gelada...")
        print("O livro está amaldiçoado!")
        dano(20)
        print("\nVocê joga o livro fora rapidamente.")
        explorar_casas()
    else:
        print("\nVocê vai para os fundos da igreja...")
        print("Encontra uma escada que desce para um porão.")
        explorar_porao_igreja()


def explorar_porao_igreja():
    global nome, itens
    print("PORÃO DA IGREJA")
    print("\nO porão é úmido e escuro.")
    print("Você encontra registros antigos da vila...")
    print("'Ano 1847 - A praga chegou. Todos morreram.'")
    print("'Ano 1848 - Algo voltou. Não são mais humanos.'")
    print("\nVocê também encontra uma passagem secreta!")
    print("\n1- Seguir a passagem secreta")
    print("2- Voltar e sair da igreja")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nVocê entra na passagem...")
        print("É um túnel estreito que parece levar para fora da vila!")
        print("Após alguns minutos caminhando, você vê luz natural!")
        print("\nO túnel te leva para uma clareira fora da floresta!")
        print(f"VITÓRIA SECRETA! {nome} encontrou a rota de fuga antiga!")
    else:
        print("\nVocê volta para cima...")
        explorar_casas()


def explorar_casas():
    global nome, itens
    print("CASAS ABANDONADAS")
    print("\nVocê entra em uma das casas...")
    print("Móveis cobertos de poeira, pratos ainda na mesa.")
    print("Parece que as pessoas saíram às pressas.")
    print("\nVocê encontra comida enlatada ainda boa e água!")
    
    if itens["revolver"]:
        print("\nTambém encontra uma caixa de munição! (+5 balas)")
    
    print("\nEnquanto você come, escuta um rangido no andar de cima...")
    print("\n1- Subir e investigar")
    print("2- Terminar de comer e sair")
    print("3- Se esconder e observar")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nVocê sobe as escadas devagar...")
        print("Encontra um quarto com a janela aberta.")
        print("O vento balança as cortinas...")
        print("\nMas então você vê pegadas recentes no chão empoeirado!")
        print("Você NÃO está sozinho na vila!")
        print("\n1- Seguir as pegadas")
        print("2- Sair pela janela")
        
        try:
            seguir = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return
            
        if seguir == 1:
            print("\nVocê segue as pegadas até outra casa...")
            encontro_sobrevivente()
        else:
            print("\nVocê sai pela janela e cai em um telhado.")
            print("Consegue descer e continua explorando a vila.")
            explorar_cemiterio()
    elif acao == 2:
        print("\nVocê termina de comer e sai da casa.")
        print("A névoa está ficando mais densa...")
        encontro_vila_noite()
    else:
        print("\nVocê se esconde embaixo da mesa...")
        print("Passos descem as escadas... Lentos... Pesados...")
        print("Uma figura encapuzada entra na sala.")
        print("\nEla para, como se sentisse sua presença...")
        chance = random.randint(1, 100)
        if chance >= 60:
            print("\nA figura sai da casa sem te ver.")
            print("Você espera alguns minutos e sai também.")
            explorar_cemiterio()
        else:
            print("\nA figura olha diretamente para você!")
            print("'INVASOR!' ela grita.")
            print("\n1- Correr")
            print("2- Tentar conversar")
            
            try:
                resposta = int(input("\nSua escolha: "))
            except:
                print("Entrada inválida.")
                return
                
            if resposta == 1:
                print("\nVocê corre para fora da casa!")
                dano(15)
                encontro_vila_noite()
            else:
                print("\nVocê levanta as mãos: 'Estou perdido! Preciso de ajuda!'")
                print("A figura para... E remove o capuz.")
                encontro_sobrevivente()


def encontro_sobrevivente():
    global nome
    print("O OUTRO SOBREVIVENTE")
    print("\nÉ uma mulher de uns 40 anos, assustada.")
    print("'Você... você é real? Não é uma daquelas COISAS?'")
    print("Ela te conta que está presa na vila há 3 dias.")
    print("'A névoa... ela não me deixa sair. Toda vez que tento, volto para cá.'")
    print("\n1- Tentar sair juntos pela estrada principal")
    print("2- Procurar outra saída pela floresta")
    print("3- Voltar para a igreja e tentar o ritual")
    
    try:
        plano = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if plano == 1:
        print("\nVocês vão juntos para a estrada principal...")
        print("A névoa fica mais densa a cada passo.")
        print("'Está vendo? Sempre acontece isso!', ela grita.")
        print("\nDe repente, você vê uma luz à frente!")
        chance = random.randint(1, 100)
        if chance >= 40:
            print("\nÉ um carro! Um motorista que passou pela estrada!")
            print("Vocês correm e acenam. O carro para!")
            print("'Entrem rápido! Essa vila é amaldiçoada!', ele diz.")
            print(f"VITÓRIA! {nome} escapou com ajuda!")
        else:
            print("\nA luz era uma ilusão... Vocês estão de volta à praça central.")
            print("'EU AVISEI!' ela chora.")
            print("A névoa começa a tomar formas humanoides...")
            print("\n[GAME OVER]")
            dano(100)
    elif plano == 2:
        print("\nVocês entram na floresta pela lateral da vila...")
        print("Seguem por horas, mas sempre voltam ao mesmo lugar.")
        print("'É inútil...', ela desiste.")
        print("\nVocê percebe algo: a bússola está girando descontroladamente!")
        if itens["bussola"]:
            print("\nEspere! Você tem uma bússola!")
            print("Você percebe que ela aponta sempre para o CENTRO da vila.")
            print("'E se a gente for na direção OPOSTA ao que ela aponta?'")
            print("\nVocês tentam... E funciona! Saem da floresta!")
            print(f"VITÓRIA INTELIGENTE! {nome} usou lógica!")
        else:
            print("\nSem uma forma de se orientar, vocês ficam perdidos.")
            print("A noite cai... E as criaturas aparecem...")
            print("\n[GAME OVER]")
            dano(100)
    else:
        print("\nVocês voltam para a igreja...")
        print("Tentam realizar o ritual juntos.")
        print("A entidade aparece: 'DUAS ALMAS... ACEITÁVEL.'")
        print("\nUm portal se abre e vocês saem da vila!")
        print(f"VITÓRIA COOPERATIVA! {nome} e a sobrevivente escaparam!")


def explorar_cemiterio():
    global nome, itens
    print("O CEMITÉRIO")
    print("\nO cemitério está nos fundos da vila.")
    print("Lápides antigas, algumas com mais de 200 anos.")
    print("Você nota que muitas têm a mesma data de morte: '13 de Outubro de 1847'")
    print("\nNo centro do cemitério há um mausoléu grande.")
    print("\n1- Entrar no mausoléu")
    print("2- Ler as lápides")
    print("3- Sair do cemitério")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        explorar_mausole()
    elif acao == 2:
        print("\nVocê lê várias lápides...")
        print("'Família Silva - Todos faleceram na praga'")
        print("'Família Oliveira - Que Deus tenha piedade'")
        print("\nUma lápide chama sua atenção:")
        print("'Aqui jaz o Padre Antônio - Ele sabia demais'")
        print("\nVocê ouve um sussurro: 'Procure meu diário... na igreja...'")
        explorar_igreja()
    else:
        print("\nVocê sai do cemitério...")
        print("Mas a névoa está ficando mais densa.")
        encontro_vila_noite()


def explorar_mausole():
    global nome, itens
    print("MAUSOLÉU")
    print("\nO mausoléu é escuro e frio.")
    print("Há caixões nas paredes... Alguns estão abertos.")
    print("No centro, um caixão de pedra com inscrições.")
    print("'Aqui repousa o fundador da vila - Coronel Mendez'")
    print("\n1- Abrir o caixão")
    print("2- Ler as inscrições")
    print("3- Sair imediatamente")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nVocê abre o caixão...")
        print("Está vazio! Mas há uma escada descendo!")
        print("\n1- Descer")
        print("2- Fechar e sair")
        
        try:
            descer = int(input("\nSua escolha: "))
        except:
            print("Entrada inválida.")
            return
            
        if descer == 1:
            print("\nVocê desce por um túnel antigo...")
            print("É uma catacumba! Ossos por todos os lados...")
            print("Mas você vê luz ao longe!")
            print("\nO túnel te leva para fora da vila!")
            print("Era uma rota de fuga secreta!")
            print(f"VITÓRIA SOMBRIA! {nome} escapou pelas catacumbas!")
        else:
            print("\nVocê fecha o caixão e sai.")
            encontro_vila_noite()
    elif acao == 2:
        print("\nVocê lê as inscrições...")
        print("'Ele trouxe a prosperidade... e a maldição.'")
        print("'O ouro estava amaldiçoado. Todos pagaram o preço.'")
        print("\nVocê agora entende: a vila foi amaldiçoada por ganância!")
        
        if itens["revolver"]:
            print("\nVocê ouve um barulho... Algo está vindo!")
            print("Uma figura espectral do Coronel aparece!")
            print("'VOCÊ NÃO SAIRÁ DAQUI!'")
            print("\n1- Atirar nele")
            print("2- Correr")
            
            try:
                defender = int(input("\nSua escolha: "))
            except:
                print("Entrada inválida.")
                return
                
            if defender == 1:
                print("\nVocê atira! O fantasma grita e se dissipa!")
                print("A maldição foi quebrada!")
                print("A névoa se dissipa e você encontra a saída!")
                print(f"VITÓRIA HERÓICA! {nome} quebrou a maldição!")
            else:
                print("\nVocê corre, mas o fantasma te persegue!")
                print("Ele te alcança...")
                print("\n[GAME OVER]")
                dano(100)
        else:
            print("\nSem forma de se defender, você sai correndo.")
            encontro_vila_noite()
    else:
        print("\nVocê sai rapidamente do mausoléu.")
        encontro_vila_noite()


def encontro_vila_noite():
    global nome
    print("A NOITE CAI NA VILA")
    print("\nO sol se põe rapidamente...")
    print("A vila fica completamente escura.")
    print("Você ouve sussurros vindos de todas as direções...")
    print("'Junte-se a nós... Fique conosco... Para sempre...'")
    print("\nFiguras sombrias começam a aparecer das casas.")
    print("\n1- Correr para a estrada")
    print("2- Se esconder em uma casa")
    print("3- Enfrentar as sombras")
    
    try:
        acao = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if acao == 1:
        print("\nVocê corre o mais rápido que pode!")
        print("As sombras te perseguem, mas você é mais rápido!")
        chance = random.randint(1, 100)
        if chance >= 50:
            print("\nVocê vê luzes de uma estrada!")
            print("Corre até ela e um carro te vê!")
            print("Você conseguiu escapar!")
            print(f"VITÓRIA POR POUCO! {nome} sobreviveu!")
        else:
            print("\nAs sombras te alcançam...")
            print("Você se junta aos habitantes eternos da vila...")
            print("\n[GAME OVER]")
            dano(100)
    elif acao == 2:
        print("\nVocê se esconde em uma casa e tranca a porta.")
        print("As sombras batem nas janelas e portas...")
        print("Mas não conseguem entrar!")
        print("\nVocê espera até o amanhecer...")
        print("Quando o sol nasce, as sombras desaparecem.")
        print("Você aproveita para sair da vila rapidamente!")
        print(f"VITÓRIA PACIENTE! {nome} sobreviveu à noite!")
    else:
        if itens["revolver"]:
            print("\nVocê saca o revólver e atira nas sombras!")
            print("Os tiros as dispersam temporariamente!")
            print("Você aproveita para correr e escapar!")
            print(f"VITÓRIA CORAJOSA! {nome} lutou e venceu!")
        else:
            print("\nSem armas, você não tem chance contra elas...")
            print("As sombras te envolvem...")
            print("\n[GAME OVER]")
            dano(100)


def encontro_riacho():
    global nome
    print("ENCONTRO COM O RIACHO")
    print("\nVocê encontra um riacho de água limpa.")
    print("Você bebe e recupera energia!")
    print("Seguindo o riacho, ele te leva para fora da floresta!")
    print(f"VITÓRIA! {nome} seguiu a natureza e sobreviveu!")


def encontro_caverna():
    global nome
    print("A CAVERNA SECRETA")
    print("\nVocê se esconde em uma caverna pequena...")
    print("Dentro, você encontra marcas de outros sobreviventes.")
    print("Uma mensagem na parede diz: 'SIGA AS ESTRELAS'")
    print("\nVocê espera anoitecer e segue as estrelas para o norte.")
    print("Após algumas horas, você encontra uma estrada!")
    print(f"VITÓRIA! {nome} usou inteligência e paciência!")


def encontro_cabana_misteriosa():
    global nome, itens
    print("A CABANA MISTERIOSA")
    print("\nA cabana parece habitada recentemente...")
    print("Há comida fresca na mesa e um fogo aceso na lareira.")
    print("Na parede, um machado de lenhador.")
    print("\n1- Pegar o machado")
    print("2- Comer a comida")
    print("3- Sair imediatamente")
    
    try:
        escolha = int(input("\nSua escolha: "))
    except:
        print("Entrada inválida.")
        return
        
    if escolha == 1:
        itens["machado"] = True
        print("\nVocê pegou o machado!")
        print("De repente, você ouve alguém voltando...")
        print("É um velho lenhador! Ele parece assustado ao te ver.")
        print("\n'Você... você conseguiu chegar até aqui?', ele pergunta.")
        print("'A criatura te trouxe, não foi? Ela protege aqueles que são gentis.'")
        print("\nO lenhador te oferece abrigo e no dia seguinte te guia para fora da floresta!")
        print(f"FINAL SECRETO! {nome} descobriu que a bondade salva!")
    elif escolha == 2:
        print("\nVocê come a comida... Mas ela estava envenenada!")
        print("Você começa a sentir tontura...")
        dano(50)
        print("\nVocê acorda horas depois, fraco.")
        print("Alguém te salvou e te deixou perto de uma estrada.")
        print("Você consegue pedir ajuda e é resgatado!")
        print(f"VITÓRIA (com sequelas)! {nome} sobreviveu por sorte!")
    else:
        print("\nVocê sai rapidamente da cabana...")
        print("E encontra um caminho iluminado pela lua.")
        print("Seguindo-o, você encontra a civilização!")
        print(f"VITÓRIA! {nome} foi cauteloso e venceu!")
        
def caminhoDireita():
    global nome, itens

    def floresta():
        print("Você continua andando pela floresta escura, mas o caminho não leva a lugar nenhum.")
        print("Eventualmente você desiste e sucumbe às forças da floresta.")
        dano(100)

    def mina():
        itens["Picareta"] = True
        itens["Lanterna"] = True
        print("Você adentra uma mina escura, no caminho você encontra um carrinho abandonado com uma picareta e uma lanterna.")
        print("Você coletou uma picareta (Ferramenta e meio ofensivo) e uma lanterna.")
        print("Você chega em uma área onde uma barricada bloqueava o caminho. Você pode usar a picareta para limpar o caminho, mas a ferramenta é velha.")
        print("1- Arriscar a picareta")
        print("2- Dar meia volta e retornar")
        try:
            resposta = int(input())
        except:
            print("Entrada inválida.")
            return

        if resposta == 1:
            print("Você começa a usar a picareta contra a barricada")
            chance = random.randint(1, 100)

            if chance <= 10:
                print("Você faz muito barulho e acordou um dos habitantes da mina, que não gostou de ter seu sono interrompido por um visitante indesejado....")
                dano(100)

            elif 10 < chance < 40:
                itens["Picareta"] = False
                print("A picareta quebra! Você volta para a floresta.")
                floresta()
                return

            else:
                print("Você consegue desmanchar a barricada e continuar o caminho.")
                print("A bateria da lanterna é finita...")
                Battery(10)
                print("Você caminha seguindo uma linha na mina, eventualmente chegando a uma seção enorme que revela que na verdade a mina era a entrada de um enorme sistema de cavernas")
                print("Enquanto você caminhava, vê, pendurados nas parades, esqueletos e corpos em decompsição, alguns de animais, outros de pessoas... Eles estão presos a uma teia enorme")
                print("Seus pertences estão visíveis, dentre eles um facão")
                print("Você se arrisca?")
                print("1- coletar os pertences")
                print("2- Não pegar")
                try:
                    resposta = int(input())
                except:
                    print("Entrada inválida.")
                    return
                if resposta == 1:
                    itens["Facão"] = True
                    print("Você agarra o facão.")
                    print("No entanto, você acaba mexendo demais a teia e algo grande pula do teto diretamente sobre você")
                    print("1- Se desviar:")
                    print("2- Se preparar o impacto:")
                    Battery(10)
                    try:
                        resposta = int(input()) 
                    except:
                        print("Entrada inválida.")
                        return
                    if resposta == 1:
                     chance = random.randint(1, 100)
                     if chance >= 50:
                        print("Você se desvia e consegue recuar. Uma tarântula do tamanho de um urso te atacou e está se preparando para avançar contra você")
                        print("O que você faz?")
                        print("1- Usar o facão")
                        print("2- Usar a picareta")
                        print("3- Correr")
                        Battery(10)
                        try:
                            resposta = int(input())
                        except:
                            print("Entrada inválida.")
                            return
                        if resposta == 1:
                         print("A criatura avança implacavelmente você entra em combate corpo a corpo com ela. No entanto o facão não é capaz de a perfurar de frente e, maior e mais forte, ela eventualmente te domina. você se torna o novo jantar dela.")
                         dano(100)

                        elif resposta == 2:
                         print("Você se prepara com a picareta e o arquinideo avança. No entanto como o alcançe da picareta é maior, Você consegue manter a criatura afastada sem precisar se aproximar.")
                         print("O que você faz?")
                         print("1- Ir para a ofensiva")
                         print("2- Se manter na defensiva")
                         Battery(10)
                         try:
                             resposta = int(input())
                         except:
                             print("Entrada inválida.")
                             return
                         if resposta == 1:
                          itens["Picareta"] = False
                          print("Você ataca a criatura com a picareta. A picareta atinge sua cabeça e a picareta é capaz de perfurar seu exoesqueleto. Ela tomba no chão e você a finaliza. No entanto a ferramenta foi destruída de vez")
                          Battery(10)

                         else:
                          print("Como ela não consegue quebrar sua defesa, ela lança seus pelos em você. Eles atingem seus olhos e você sente uma ardência terrível e acaba cego. A criatura aproveita a oportunidade para te atacar.")
                          print("Você se torna a incubadora de seus ovos, cego(a) enquanto aguarda uma morte agonizante que parece nunca chegar")
                          dano(100)

                        else:
                         print("Quando você vira e começa a correr, você percebe que o caminho se desfez e a aranha te pega pelas costas.")
                         dano(100)   

                     else:
                      print("Você demora demais e a criatura, uma gigantesca aranha, cai já com as presas sobre a sua cabeça.")
                      dano(100)
                    else:
                     chance = random.randint(1,100)
                     if chance >= 55:
                      itens["Facão"] = False
                      print("Você consegue virar o facão para cima na última hora. Uma aranha havia te atacado, mas a cabeça dela se choca com o facão por baixo de seu exoesqueleto. Ela morre instantâneamente") 
                      print("No entanto ela caiu em cima de você, e você é imobilizado. Você se liberta após ser obrigado a cerrar uma das pernas dela com o facão. O facão quebrou no processo.")
                      dano(30)   
                      Battery(10)

                     else:
                        print("Você não consegue se armar e a aranha te prende no chão, e ela te finaliza.")
                        dano(100)

                    itens["Desodorante"] = True
                    itens["isqueiro"] = True
                    print("Você continua andando após ter finalizado a aranha. Dentre as vítimas do monstro, você encontra uma mochila com alguns mantimentos.")
                    print("Você coletou um desodorante e um isqueiro")
                    print("Você continua andando até ver que a caverna leva a 2 diferentes camnhos")
                    Battery(10)
                    print("1- Seguir o caminho da direita, que leva para cima")
                    print("2- Seguir o caminho da esquerda, que parece descer mais")
                    try:
                        resposta = int(input())
                    except: 
                        print("Entrada inválida.")
                        return
                    if resposta == 1 and itens["Picareta"]:
                        print("O caminho estava bloqueado por um velho portão, que você consegue arrombar com a picareta.")
                        print("Seguindo o caminho, inexplicavelmente você acaba saindo nos esgotos da cidade próxima, e a rota para a caverna simplesmente desapareceu...")
                        print("Você conseguiu retornar a civlização por um bueiro. O médico que o(a) atendeu coletou amostras do sangue da aranha em suas roupas")
                        print("Após o caso, o médico misteriosamente é assassinado, as testemunhas do seu caso desapareceram e você é intimado por homens de terno a nunca mais falar nada sobre o assunto")
                        print("A última coisa que você vê antes deles irem embora é a logo da CIA em seus paletós...")
                        print("Você sobreviveu... Mas se sua boca não for um túmulo, ela certamente se tornará O SEU túmulo")
                        print(f"Parabéns {nome}, você sobreviveu com os itens: Picareta, Lanterna, Desodorante, isqueiro ")
                        print("Deseja jogar novamente? s/n")
                        escolha = input().strip().lower()
                        if escolha == "s":
                          introducao()
                          return
                        return
                    elif resposta == 2 and itens["Picareta"]:
                     print("Antes que você pudesse seguir o caminho da esquerta, você ouve alguns barulhos por trás de você")
                     print("Quando você vira, você acaba se encontrando com um mar de dezenas de aranhas que parecem ter saido do corpo da maior, que você matou")
                     print("Elas são do tamanho de cachorros pequenos e são rápidas. Você não tem como lutar contra elas todas.")
                     print("O que você faz?")
                     print("1- Tentar a sorte correndo")
                     print("2- Tentar ver o que da pra fazer com os mantimentos que você coletou")
                     print("3- Dar meia volta")
                     Battery(20)
                     try:
                        resposta = int(input())
                     except: 
                        print("Entrada inválida.")
                        return
                     
                     if resposta == 1:
                      print("Você tenta correr mas elas rapidamente te imobilizam. Você sofre uma morte lenta e dolorosa")
                      dano(100)
                    
                     
                     
                     elif resposta == 2 and itens["Desodorante"] and itens["isqueiro"]:
                        print("Você usa o desodorante como lança chamas improvisado com o isqueiro, e consegue abrir caminho por entre as aranhas, queimando várias delas.")
                        print("As que sobraram são intimidadas pelo fogo e fogem, te deixando em paz... Por enquanto... ")
                        Battery(10)
                        print("Você não vê escolha a não ser seguir o caminho da esquerda")
                        print("Você acaba dando de cara com dois caminhos. Um começava a subir novamente e, o outro, era uma descida ainda maior")
                        print("O que você faz?")
                        print("1- Descer")
                        print("2- Subir")
                        try:
                            resposta = int(input())
                        except:
                            print("Entrada inválida.")
                            return
                        if resposta == 1:
                         Battery(5)
                         print("Ao descer, você inexplicavelmente acaba saindo em uma entrada da caverna para a floresta. Ao caminhar, você acaba saindo em uma estrada próxima, assim escapando com vida.")
                         print("Você conseguiu retornar a civlização por um bueiro. Infelizmente todos desacreditam da sua história e você é internado em um hospital psiquiátrico.")
                         print(f"Parabéns {nome}, você sobreviveu com os itens: Lanterna, Facão, Desodorante, isqueiro ")
                         print("Você deseja jogar denovo?(s/n)")
                         escolha = input().strip().lower()
                         if escolha == "s":
                          introducao()
                          return
                        else:
                            print("Você sobe quando percebe que o caminho era longo... Muito longo....")
                            Battery(30)
                     
                     else:
                      print("Você acaba cercado e seu fim é triste")
                      dano(100)
                      return       


                    elif resposta == 2 and itens["Picareta"] == False:
                     print("Antes que você pudesse seguir o caminho da esquerda, você ouve alguns barulhos por trás de você")
                     print("Quando você vira, você acaba se encontrando com um mar de dezenas de aranhas que parecem ter saido do corpo da maior, que você matou")
                     print("Elas são do tamanho de cachorros pequenos e são rápidas. Você não tem como lutar contra elas todas.")
                     print("O que você faz?")
                     print("1- Tentar a sorte correndo")
                     print("2- Tentar ver o que da pra fazer com os mantimentos que você coletou")
                     print("3- Dar meia volta")
                     Battery(20)
                     try:
                        resposta = int(input())
                     except: 
                        print("Entrada inválida.")
                        return
                     
                     if resposta == 1:
                      print("Você tenta correr mas elas rapidamente te imobilizam. Você sofre uma morte lenta e dolorosa")
                      dano(100)
                    
                     
                     
                     elif resposta == 2 and itens["Desodorante"] and itens["isqueiro"]:
                        print("Você usa o desodorante como lança chamas improvisado com o isqueiro, e consegue abrir caminho por entre as aranhas, queimando várias delas.")
                        print("As que sobraram são intimidadas pelo fogo e fogem, te deixando em paz... Por enquanto... ")
                        Battery(10)
                        print("Você não vê escolha a não ser seguir o caminho da esquerda")
                        print("Você acaba dando de cara com dois caminhos. Um começava a subir novamente e, o outro, era uma descida ainda maior")
                        print("O que você faz?")
                        print("1- Descer")
                        print("2- Subir")
                        try:
                            resposta = int(input())
                        except:
                            print("Entrada inválida.")
                            return
                        if resposta == 1:
                         Battery(5)
                         print("Ao descer, você inexplicavelmente acaba saindo em uma entrada da caverna para a floresta. Ao caminhar, você acaba saindo em uma estrada próxima, assim escapando com vida.")
                         print("Você conseguiu retornar a civlização por um bueiro. Infelizmente todos desacreditam da sua história e você é internado em um hospital psiquiátrico.")
                         print(f"Parabéns {nome}, você sobreviveu com os itens: Lanterna, Facão, Desodorante, isqueiro ")
                         print("Você deseja jogar denovo?(s/n)")
                         escolha = input().strip().lower()
                         if escolha == "s":
                          introducao()
                          return
                        else:
                            print("Você sobe quando percebe que o caminho era longo... Muito longo....")
                            Battery(30)





                    else:
                     print("O caminho está bloqueado por um velho portão. Sem meios de o arrombar, você não tem escolha a não ser voltar")
                     print("Você perde bateria bastante bateria no caminho de ida e volta da direita")
                     Battery(20)
                     print("Quando você volta, você acaba se encontrando com um mar de dezenas de aranhas que parecem ter saido do corpo da maior, que você matou")
                     print("Elas são do tamanho de cachorros pequenos e são rápidas. Você não tem como lutar contra elas todas.")
                     print("O que você faz?")
                     print("1- Tentar a sorte correndo")
                     print("2- Tentar ver o que da pra fazer com os mantimentos que você coletou")
                     print("3- Dar meia volta")
                     try:
                        resposta = int(input())
                     except:
                        print("Entrada inválida.")
                        return
                     
                     if resposta == 1:
                      print("Você tenta correr mas elas rapidamente te imobilizam. Você sofre uma morte lenta e dolorosa")
                      dano(100)
                    
                     
                     
                     elif resposta == 2 and itens["Desodorante"] and itens["isqueiro"]:
                        print("Você usa o desodorante como lança chamas improvisado com o isqueiro, e consegue abrir caminho por entre as aranhas, queimando várias delas.")
                        print("As que sobraram são intimidadas pelo fogo e fogem, te deixando em paz... Por enquanto... ")
                        Battery(10)
                        print("Você não vê escolha a não ser seguir o caminho da esquerda")
                        print("Você acaba dando de cara com dois caminhos. Um começava a subir novamente e, o outro, era uma descida ainda maior")
                        print("O que você faz?")
                        print("1- Descer")
                        print("2- Subir")
                        try:
                            resposta = int(input())
                        except:
                            print("Entrada inválida.")
                            return
                        if resposta == 1:
                         Battery(5)
                         print("Ao descer, você inexplicavelmente acaba saindo em uma entrada da caverna para a floresta. Ao caminhar, você acaba saindo em uma estrada próxima, assim escapando com vida.")
                         print("Você conseguiu retornar a civlização por um bueiro. Infelizmente todos desacreditam da sua história e você é internado em um hospital psiquiátrico.")
                         print(f"Parabéns {nome}, você sobreviveu com os itens: Lanterna, Facão, Desodorante, Isqueiro ")
                         print("Você deseja jogar denovo?(s/n)")
                         escolha = input().strip().lower()
                         if escolha == "s":
                          introducao()
                          return

                        else:
                            print("Você sobe quando....")
                            Battery(10)

                     

                     else:
                      print("Você acaba cercado e seu fim é triste")
                      dano(100)
                    
                        


                        
                    
                    

                


                else:
                    print("Você continuou reto. Um pingo de saliva pinga do alto diretamente em você")
                    print("Ao olhar pra cima, você percebe uma gigantesca aranha dormindo. Ela parece não ter te percebido")
                    print("Até que...")
                    print("Distraindo-se com a presença do enorme animal, você acaba tropeçando e caindo em um buraco semelhante a um funil, e seu rosto e torso ficam presos na teia")
                    print("Você não consegue se soltar sem o facão ou qualquer lâmina, seus braços estão presos você não enxerga nada pois seus olhos estão diretamente ofuscados pela teia")
                    print("A aranha acordou...")
                    dano(100)
                    


        else:
            floresta()

    def fuga():
        print("Você vira na direção contrária e corre")
        print("Enquanto você anda, você acaba econtrando uma entrada subterrânea. Uma mina abandonada no meio da floresta. O que você faz?")
        print("1- Entrar")
        print("2- Continuar reto")
        try:
            resposta = int(input())
        except:
            print("Entrada inválida.")
            return

        if resposta == 1:
            mina()
        else:
            floresta()

    def SP():
        print("Você segue a trilha de pegadas até eventualmente acabar encontrando uma ossada atrás de uma arvore. A chave do carro no entanto estava presente.")
        itens["Chave_carro"] = True
        print("Você coletou a chave")
        print("A criatura estava com um machado em uma das mãos, seu sangue congela e você paraliza de medo enquanto o ser te encara.")
        print("Você finalmente desperta quando o monstro pula da arvore e começa a correr em toda a velocidade atrás de você. O que você faz?.")
        print("1- Correr o mais rápido possível até o carro")
        print("2- Correr em direção a mata")
        try:
            resposta = int(input())
        except:
            print("Entrada inválida.")
            return

        if resposta == 1:
            print("A criatura é mais rápida que você dentre as árvores e ela te alcança, ela te desmembra com o machado.")
            dano(100)
        else:
            print("Enquanto você corre pela mata, você acaba dando de cara com outra criatura, enquanto ela se alimentava de um cadáver, e ela ergue a cabeça na sua direção, furiosa de ter seu jantar interrompido")
            print("A criatura que te perseguia também para e os monstros começam a intimidar um ao outro, talvez disputando pra saber qual deles irá te finalizar")
            print("O monstro do machado avança")
            print("Você estava na sua linha de ataque enquanto ele tentava atacar a criatura")
            print("1- se agachar")
            print("2- esquivar-se para o lado")
            try:
                resposta = int(input())
            except:
                print("Entrada inválida.")
                return

            if resposta == 1 and itens["Chave_carro"]:
                print("Você consegue se desviar do ataque e a luta começa, enquanto os monstrons se enfrentam, eles não percebem sua presença e você tem a oportunidade de fugir")
                print("Você consegue chegar ao carro e dar partida")
                print(f"{nome}, Até o momento você só teve contato com os itens: Chave_carro")
                print("Você consegue escapar, e após alguns momentos dirigindo pela floresta, você consegue sair da floresta. Suas únicas preocupações agora será explicar a políciapor que o carro de uma pessoa desaparecida está em sua posseção.")
                print("Você sobreviveu apenas para acabar como um suspeito nas dezenas de casos de desaparecimento naquela floresta. Você deseja jogar denovo?(s/n)")
                escolha = input().strip().lower()
                if escolha == "s":
                    introducao()
                    return
            else:
                print("Você é acertado em cheio pela machadada do monstro. Você mal consegue se arrastar para longe antes de sucumbir ao sangramento. Seu corpo fica ao lado da luta, atuando como um troféu para o vencedor.")
                dano(100)

    def CF():
        print("No porta-malas você encontra algumas ferramentas, incluindo uma chave de fenda, o que lhe permite fazer uma ligação direta")
        itens["Chave_fenda"] = True
        print("Você coletou a chave de fenda.")
        print("Enquanto você tenta fazer, você ouve vários sons de passos e vozes se aproximando, e ao checar, vê várias pessoas caminhando de branco em linha reta. O que você faz?")
        print("1- Se abaixar, se esconder e ficar o mais quieto possível")
        print("2- Tentar acelerar o processo")
        try:
            resposta = int(input())
        except:
            print("Entrada inválida.")
            return

        if resposta == 1 and itens["Chave_fenda"]:
            print("Eventualmente qual quer coisa que estava passando vai embora, e você consegue finalizar o processo, dando partida e finalmente sendo capaz de escapar da floresta. Você ainda terá que lidar com as autoridades depois. Deseja jogar novamente?")
            escolha = input().strip().lower()
            if escolha == "s":
                introducao()
                return
        else:
            print("Você é visto antes que a procissão passe e sua alma se junta a marcha.")
            dano(100)

    def Cabana():
        print("A cabana está vazia. Você encontra comida e água")
        print("Após se alimentar e matar sua sede, você explora melhor a cabana")
        print("No porão, você acaba encontrando uma carabina e alguns cartuchos")
        print("Pegar?")
        print("1- Se armar")
        print("2- Não pegar")
        try:
            resposta = int(input())
        except:
            print("Entrada inválida.")
            return

        if resposta == 1:
            itens["rifle"] = True
            print("O peso da carabina e suas munições é desconfortável, mas ao menos você se sente seguro")
            print("Você checa seu celular e são 23:57. A meia noite está a caminho...")
            print("Você ouve sons distantes como gritos, barulhos tão altos que parecem tiros, e um grito sobre-humano. Você não estava sozinho na floresta.")
            print("Alguns minutos depois, um rosnado é ouvido perigosamente perto da cabana. Ao olhar pela janela, algo gelado percorre sua espinha.")
            print("Uma criatura estranha passa em frente à casa carregando um corpo. O monstro é grande demais para ser um urso.")
            print("Por azar, a criatura olha diretamente para sua janela e nota sua presença. Ela larga o corpo e avança!")
            print("1- Correr")
            print("2- Sacar o rifle")
            try:
                resposta = int(input())
            except:
                print("Entrada inválida.")
                return

            if resposta == 1 and itens["rifle"]:
                print("Você consegue escapar pela porta dos fundos da cabana. A grande besta atravessa a parede destruindo a velha estrutura.")
                print("Ela percebe que seu cadáver não está nos escombros e começa a te perseguir.")
                print("Após algum tempo correndo, você consegue colocar distância entre você e a criatura. Você tem a chance de virar e atirar.")
                print("1- virar, mirar e atirar")
                print("2- Continuar correndo")
                try:
                    resposta = int(input())
                except:
                    print("Entrada inválida.")
                    return

                if resposta == 1:
                    chance = random.randint(1, 100)
                    if chance >= 50:
                        print("O tiro acerta em cheio na cabeça da criatura.")
                        print("O grosso calibre da carabina despedaça sua cabeça e ela cai no chão.")
                        print("Após finalizar a criatura, você nota uma trilha misteriosamente surgida entre as árvores.")
                        print(f"Você encontrou o caminho para escapar da floresta. Parabéns, {nome}, você sobreviveu....?")
                        print("Deseja jogar novamente? s/n")
                        escolha = input().strip().lower()
                        if escolha == "s":
                            introducao()
                            return
                    else:
                        print("Você erra o tiro. O tempo que perdeu mirando permitiu que a criatura o alcançasse e desferisse um golpe.")
                        dano(60)
                        print("Você começa um embate físico com a criatura. Quais são suas decisões?")
                        print("1- Tentar mirar o rifle novamente mesmo a curta distância")
                        print("2- Dar uma coronhada")
                        try:
                            resposta = int(input())
                        except:
                            print("Entrada inválida.")
                            return

                        if resposta == 1:
                            print("A criatura instantanêamente rasga o seu torso, trazendo suas entranhas para fora. Ela nem ao menos te finaliza antes de começar a se banquetear.")
                            dano(40)
                        else:
                            print("A criatura é atordoada por um momento com o impacto, no entanto a coronha do rifle quebra.")
                            print("1- se aproveitar da fraqueza e pressionar")
                            print("2- Virar e correr")
                            try:
                                resposta = int(input())
                            except:
                                print("Entrada inválida.")
                                return
                            if resposta == 1:
                                print("Movido pelo desespero e pela vontade de sobreviver, você enfia seus dedos nos olhos da criatura.")
                                print("Ela grita de dor em agonia, quase te ensurdecendo, e cai no chão se contorcendo, mas antes de cair, ela se lança para frente desesperadamente, tentando revidar. Você é acertado pelas garras")
                                dano(35)
                                print("Sangrando pesadamente, você consegue se distânciar, deixando para trás os gritos de agonia e... Medo? Da criatura. Parece que ela não é o único predador desse lugar, e seus berros de dor atrairão quaisquer outras monstruosidades que se aproveitarão de seu estado.")
                                print("Você consegue escapar da floresta, colapsando ao lado de uma estrada devido a perda de sangue. Você é encontrado e socorrido, por um milagre conseguindo sobreviver. No entanto, suas histórias são diminuidas e todos acreditam que você foi atacado(a) por um urso.")
                                print("Deseja jogar novamente?")
                                escolha = input().strip().lower()
                                if escolha == "s":
                                    introducao()
                                    return
                            else:
                                print("A criatura, enfurecida, te alcança e você é mogado")
                                dano(100)
                    print("Você continua correndo. A criatura, faminta, ganha velocidade e te alcança.")
                    print("Ela te derruba no chão com uma patada nas costas e te finaliza ali mesmo.")
                    dano(100)
            else:
                print("Você não consegue sacar o rifle a tempo. A criatura atravessa a parede e cai sobre você.")
                print("As paredes esmagam seu corpo antes da criatura afundar suas presas em seu pescoço.")
                dano(100)

        else:
            print(f"{nome} não precisa de armas, ele(a) se sente melhor sem elas.")
            print("Você checa seu celular e são 23:57. A meia noite está a caminho...")
            print("Você acaba")
            print("1- Correr")
            print("2- Se esconder")
            try:
                resposta = int(input())
            except:
                print("Entrada inválida.")
                return

            if resposta == 1:
                print("Você foge pelos fundos. A criatura destrói a cabana.")
                print("Enquanto corre, você se depara com uma vala enorme, fundo não visível.")
                print("1- Tentar pular")
                print("2- Tentar dar a volta")
                try:
                    resposta = int(input())
                except:
                    print("Entrada inválida.")
                    return

                if resposta == 1:
                    print("Você pula, mas cai. Estranhamente, acorda no final da trilha, de volta à civilização.")
                    print(f"{nome} sobreviveu...? Talvez...")
                    print("Deseja jogar novamente? s/n")
                    escolha = input().strip().lower()
                    if escolha == "s":
                        introducao()
                        return
                else:
                    print("Enquanto tenta dar a volta, você acaba dando de cara na mata pesada e a criatura te cerca, você não pussui nem a chance de se defender.")
                    dano(100)
            else:
                print("Você se esconde atrás de um armário.")
                print("A cabana desaba sobre você e a criatura encontra seu corpo.")
                dano(100)

 
    print("Você foi pelo caminho da direita. A trilha é iluminada pela luz da lua, a estrada é limpa, mas o silêncio é desconfortante....")
    print("Você caminha pelo o que parece ser horas, e nada acontece. A saída não parece estar perto, e a noite se aprofunda. O que você faz?")
    print("1- sair da trilha")
    print("2- Continuar na trilha")
    try:
        resposta = int(input())
    except:
        print("Entrada inválida.")
        return

    if resposta == 1:
        print("Ao sair da rota da trilha, você anda mata adentro, e a sensação de andar em círculos não desaparece. Ao olhar pra trás, percebe que a trilha em que você andava simplesmente desapareceu.")
        print("Eventualmente você encontra uma velha cabana de madeira, aparentemente abandonada.")
        print("A noite está vindo. Os ventos se tornam gelados e os animais selvagens começam a caçar")
        print("1- Entrar")
        print("2- Ignorar")
        try:
            resposta = int(input())
        except:
            print("Entrada inválida.")
            return

        if resposta == 1:
            Cabana()
        elif resposta == 2:
            print("Enquanto você anda pela madrugada, ainda afetado pelo frio, você acaba se deparando em um carro trancado e abandonado em uma clareira, uma velha 4x4, empoeirada mas de certa forma intacta")
            print("Você se lembra de supostas histórias sobre pessoas que desapareceram na região, contada pelos locais. Você encontra algumas pegadas que levam rumo as partes mais fundas da floresta. O que fazer?")
            print("1- Quebrar o vidro do carro")
            print("2- seguir as pegadas")
            try:
                resposta = int(input())
            except:
                print("Entrada inválida.")
                return

            if resposta == 1:
                print("Ao quebrar o vidro do carro com uma pedra, você estica o braço para destrancar a porta, mas seu braco é acidentalmente arranhado pelos cacos de vidro que sobraram")
                dano(2)
                print("A chave não estava na ignição, terá de procurá-la")
                print("Você pode checar o porta-malas por suplimentos")
                print("1- ignorar e sair para investigar as pegadas")
                print("2- Checar o porta-malas")
                try:
                    resposta = int(input())
                except:
                    print("Entrada inválida.")
                    return

                if resposta == 1:
                    SP()
                else:
                    CF()
            elif resposta == 2:
                SP()

    elif resposta == 2:
        print("Você decide continuar seguindo pela trilha principal. A lua ilumina o caminho, mas o silêncio é tão profundo que incomoda.")
        print("Depois de alguns minutos caminhando, você percebe que há passos atrás de você… passos idênticos aos seus.")
        print("Você acelera o ritmo. Os passos também aceleram.")
        print("De repente, você vê uma silhueta parada no meio da trilha, bloqueando seu caminho.")
        print("Ao se aproximar, você percebe que… é você mesmo. Idêntico. Mesma roupa. Mesma altura. Mesmo rosto.")
        print("Mas há uma diferença: o outro ‘você’ tem um dos olhos completamente preto, sem pupila, sem brilho.")
        print("Ele sorri. Um sorriso que você sabe que jamais faria.")
        print("\nDeseja continuar andando em direção à criatura?")
        print("1- Continuar")
        print("2- Correr de volta")
        try:
            acao = int(input())
        except:
            print("Entrada inválida.")
            return

        if acao == 1:
            print("Você dá um passo à frente. A criatura imita exatamente seu movimento.")
            print("Você levanta a mão. Ela levanta também. Porém, algo perturbador acontece…")
            print("Ela começa a andar na sua direção mesmo quando você está parado. Ela não está mais te imitando.")
            print("Seu outro ‘eu’ chega a poucos centímetros do seu rosto.")
            print("Ele sussurra com sua própria voz: 'Você não deveria estar aqui.'")
            print("A criatura segura seu rosto com as duas mãos. Você sente algo queimando por dentro.")
            print("1- Tentar se soltar")
            print("2- Permanecer imóvel")
            print("3- Enfrentar a criatura diretamente")
            try:
                escolha_final = int(input())
            except:
                print("Entrada inválida.")
                return

            if escolha_final == 1:
                print("Você empurra a criatura com toda sua força. Ela dá dois passos para trás…")
                print("A criatura salta sobre você e empurra sua cabeça para dentro do vazio negro.")
                print("Seu corpo desaparece instantaneamente.")
                dano(100)
            elif escolha_final == 2:
                print("Você fica imóvel. A criatura encosta a testa na sua e sussurra:")
                print("'Eu sou você… mas você não é eu.'")
                print("Sua consciência se apaga enquanto seu corpo cai sem vida.")
                dano(100)
            elif escolha_final == 3:
                print("Você encara a criatura. Ela sorri, confiante de que você não teria coragem.")
                print("Você dá um passo firme. A criatura replica… mas com atraso.")
                print("Uma falha. Uma fraqueza.")
                print("\nComo atacar?")
                print("1- Soco (30% de chance de acertar)")
                print("2- Chute (40% de chance de acertar)")
                try:
                    ataque = int(input())
                except:
                    print("Entrada inválida.")
                    return

                if ataque == 1:
                    chance = random.randint(1, 100)
                    if chance <= 30:
                        print("Seu soco acerta em cheio o rosto da criatura!")
                    else:
                        print("Você erra o soco. A criatura segura seu braço e quebra seu pescoço.")
                        dano(100)
                elif ataque == 2:
                    chance = random.randint(1, 100)
                    if chance <= 40:
                        print("Seu chute acerta o peito da criatura, que recua vários passos!")
                    else:
                        print("Você erra o chute. A criatura toca sua testa e arranca sua alma do corpo.")
                        dano(100)

                print("A criatura grita — um som duplo, distorcido. Ela cambaleia, vulnerável.")
                print("1- Continuar atacando")
                print("2- Derrubar e imobilizar")
                try:
                    final_luta = int(input())
                except:
                    print("Entrada inválida.")
                    return

                if final_luta == 1:
                    print("Você avança com tudo, desferindo golpes precisos. O olho preto explode como tinta.")
                    print("A criatura se desfaz no ar. Você sai da floresta completamente ileso.")
                    print("\nFIM (Vitória Total – sem sequelas).")
                    print("Você deseja jogar denovo?(s/n)")
                    escolha = input().strip().lower()
                    if escolha == "s":
                     introducao()
                     return
                else:
                    print("Você derruba a criatura e a imobiliza. Ela se desintegra como poeira escura.")
                    print("Você se levanta, sem nenhum ferimento. Finalmente livre.")
                    print("\nFIM (Final Bom – você venceu e saiu ileso).")
                    print("Você deseja jogar denovo?(s/n)")
                    escolha = input().strip().lower()
                    if escolha == "s":
                     introducao()
                     return
        else:
            fuga()


def introducao():
    global nome
    reset_game()
    print("Bem vindo à floresta da caveira. Você é um(a) turista que zombou das lendas locais e se acabou perdendo, agora você deve encontrar uma maneira de sair")
    nome = input("Para começar, digite seu nome: ")
    jogo()


def jogo():
    global nome
    print(f"{nome}, após muito tempo de caminhada e chegar a lugar nenhum, a trilha se parte em dois caminhos. Digite sua escolha.")
    print("1- Ir para a esquerda")
    print("2- Ir para a direita")
    print("3- Não")
    try:
        opcao = int(input())
    except:
        print("Entrada inválida.")
        jogo()
        return

    if opcao == 1:
        caminhoEsquerda()
    elif opcao == 2:
        caminhoDireita()
    else:
        print("Bem... Você não tem escolha...")
        jogo()


introducao()
