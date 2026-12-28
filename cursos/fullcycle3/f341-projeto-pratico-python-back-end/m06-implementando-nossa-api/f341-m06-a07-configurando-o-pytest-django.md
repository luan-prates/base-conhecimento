---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Implementando nossa API"
aula: 7
titulo: "Configurando o pytest django"
duracao: "05:56"
status: transcrita
conteudo_id: 12358
video_id: "79d10881-a8a8-46f1-a503-1aeb83ae6744"
temas: []
---

# Configurando o pytest django

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Implementando nossa API](f341-m06-implementando-nossa-api.md)

← [Testes de API](../m06-implementando-nossa-api/f341-m06-a06-testes-de-api.md) · [Criando o modelo Category](../m06-implementando-nossa-api/f341-m06-a08-criando-o-modelo-category.md) →

## Transcrição

**[00:00]** A gente acabou de escrever o nosso primeiro teste end-to-end aqui, um teste de API no fim das contas. E agora a gente quer conseguir executar ele que nem a gente executava os nossos outros testes. Por exemplo, quando eu venho aqui e digito PyTest, você vai ver que ele não está encontrando o nosso teste do Django. E eu posso até tentar forçar a barra e, por exemplo, vir aqui, pegar o path pra esse meu arquivo, deixa eu abrir ele aqui, copy path, e tentar rodar o PyTest e passar ele, e ele vai dar um erro. Eu acho que agora ele até encontrou o meu teste, porque eu passei diretamente o caminho pra ele, mas ele vai dar um erro aqui falando que não está bem configurado o seu Django, você precisava setar isso, setar aquilo, enfim. Qual que é o problema? O problema é que o Django é uma framework e ele precisa de alguns steps do que a gente chama de bootstrap, ou inicialização.

**[00:47]** Ele precisa de algum espaço pra serem executados pra realmente funcionar, digamos assim. Não é que tenha um script Python simples que você só roda Python, o nome do script e pronto. Não é à toa que a gente utiliza, por exemplo, o manage para o manage.py pra executar nossos testes, pra rodar nosso servidor e tudo mais. Então tem uma maneira sim da gente conseguir utilizar o PyTest, porque basicamente o que eu quero é falar o seguinte, olha, eu quero alguns passos do que o manage.py faz pra inicializar o nosso projeto, só que eu quero, quando ele faz python-manage.py-test, só que eu quero utilizar o PyTest pra isso. Então a gente vai primeiro instalar uma biblioteca que facilita a nossa vida, que é a PyTestDjango. Então você vai colocar pip install, como sempre, pytest-django, tá bom? Vou até dar um zoom aqui pra você conseguir ver, aqui embaixo ó, pip install, pytest-django, e deixa eu dar um enter aqui, mais uma vez a minha já estava instalada, então você vai ter que ter alguma mensagem de que, olha, PyTestDjango foi instalado com sucesso, ou algo do tipo.

**[01:47]** Então agora que a gente instalou essa biblioteca, a gente precisa ir no nosso PyTest.ini, lembra aquele nosso arquivo de configuração do PyTest, e mudar algumas coisinhas aqui. Eu vou mudar o PythonPath de ponto, eu vou falar que agora o PythonPath dele é o src, porque basicamente todos os nossos testes vão realmente viver aqui dentro, tá bom? E aqui eu vou colocar django-settings em, tudo em caixa alta, django-settings-module, e não é config.settings, qual que é o nosso caminho, django-project.settings, e agora lembra que não precisa se preocupar em colocar o src aqui, porque você na verdade já adicionou o src no PythonPath para o seu PyTest também, então é bom inclusive que isso fica parecido, ou seja, a execução de teste fica bem parecida com a execução do nosso projeto também, porque a gente tinha adicionado o src no nosso PythonPath pelo manage.py.

**[02:41]** Então perfeito, agora a gente está sim adicionando o nosso src no PythonPath, a gente está falando para o nosso PyTest qual que é o caminho do django-settings-module, e olha como é parecido com o que a gente fez aqui, isso aqui foi o que a gente adicionou, ou melhor, o manage.py já vem com esse set-default que é para definir para onde que o django-settings-module aponta, então a gente está fazendo praticamente algo parecido aqui no nosso PyTest.ini, porque eu vou inicializá-lo através do PyTest e não através do manage.py. E por fim, não é obrigatório, mas é interessante você colocar os PythonFiles, os padrões desses arquivos Python que você quer encontrar nos seus testes, e deixa eu só confirmar se ele sugeriu o que eu já queria colocar aqui, eu acho que sim, mas eu vou copiar e colar por via das dúvidas, então eu já vou explicar o que cada um desses está fazendo.

**[03:28]** Peraí, eu acho que foi coisa de mais aqui, deixa eu apagar, copiar, beleza. Então basicamente eu estou falando para ele encontrar dentro desse meu projeto, ou dentro do meu src no caso, qualquer arquivo de teste que seja testes.py, que comece com test, underline e qualquer coisa, que comece com qualquer coisa, underline test, e comece com qualquer coisa, underline test, no singular. Então praticamente eu estou, como posso dizer, configurando o meu PyTestDiscovery, tá bom? Então testdiscovery é basicamente como a sua framework, como a sua suite de testes encontra arquivos de teste, como ela sabe o que é um arquivo para ignorar, um arquivo de produção, um arquivo de aplicação, e o que é um arquivo de teste, então basicamente o jeito da gente dizer para o PyTest é assim, tá bom? Então agora, se eu executar PyTest e aquele meu arquivo de teste, você vai ver que ele rodou perfeitamente, olha só que legal, e se eu rodar só PyTest, opa, tem que rodar certo, né?

**[04:22]** Você vai ver que ele rodou agora 44, não sei se você tinha percebido que antes a gente tinha 43, mas o mais importante é que você vai ver que ele rodou todos os nossos testes em core, e agora ele também rodou o nosso teste em django, então isso é legal porque agora o nosso teste está sendo executado com o PyTest também, então caso a gente tivesse uma integração que rodava só PyTest na nossa CI ou coisa do tipo, isso estaria funcionando também, e a gente não precisa agora ficar rodando dois comandos diferentes. Então eu geralmente gosto de usar PyTest para tudo, para não ter que ficar rodando manage.pytest, e só para te mostrar uma coisa, o manage.pytest continua funcionando, só que é claro que eu tenho que colocar Django Project aqui, o que é meio chato, e olha que legal que agora eu consigo só rodar o PyTest e eu nem preciso ficar me preocupando com essa questão do Django Project, do AppCategory, ou coisa do tipo.

**[05:07]** Então assim a gente conseguiu verificar, ou melhor, executar o nosso teste, e uma última coisa que eu queria verificar aqui, olha só que legal, no nosso teste.py agora, tem aqui a nossa setinha, o nosso símbolo de play, para eu conseguir rodar os meus testes do Django pelo VS Code, olha que legal. Então você vai ver que aqui ele está rodando direitinho, aqui está com muito zoom, então fica um pouco difícil de ver, mas você vai perceber que olha só que legal, está aqui o nosso teste desse category, e se eu mandar executar todos os testes da aplicação, deixa eu clicar aqui, acho que é aqui que eu executo todos, você vai ver que ele executou os 44, e é bem fácil de ver o que é teste do nosso core, da nossa application layer para baixo, e o que é teste do que está nos detalhes, do que está mais fora da nossa camada, seja o nosso adapter, o nosso web framework, coisa do tipo, que está aqui dentro de Django Project.

---

← [Testes de API](../m06-implementando-nossa-api/f341-m06-a06-testes-de-api.md) · [Criando o modelo Category](../m06-implementando-nossa-api/f341-m06-a08-criando-o-modelo-category.md) →
