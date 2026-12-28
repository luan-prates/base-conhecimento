---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Ambientes virtuais"
aula: 3
titulo: "Selecionando o interpretador de Python nas IDEs"
duracao: "06:02"
status: transcrita
conteudo_id: 692
video_id: "b2e486d1-8a01-4f44-8f51-542694c13223"
temas: []
---

# Selecionando o interpretador de Python nas IDEs

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Ambientes virtuais](as22-m04-ambientes-virtuais.md)

← [Criando e ativando seu ambiente virtual](../m04-ambientes-virtuais/as22-m04-a02-criando-e-ativando-seu-ambiente-virtual.md) · [Quiz – Ambientes virtuais](../m04-ambientes-virtuais/as22-m04-a04-quiz-ambientes-virtuais.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Fala galera, nessa aula aqui eu quero mostrar para vocês como é que vocês podem escolher o interpretador de Python, escolher o ambiente virtual que vocês querem trabalhar usando as IDEs que a gente viu aqui ao longo do curso. Então essa é uma aula muito importante porque é uma das principais dúvidas que a gente recebe. As pessoas instalam, por exemplo, pandas em algum lugar no ambiente global, abrem o VS Code, abrem o Python, tentam rodar o comando e percebem que ainda não está funcionando. Então provavelmente o que acontece nesses casos é que a pessoa instalou em algum lugar do computador dela e o VS Code, o PyCharm, seja o que for, está rodando em algum outro interpretador e a pessoa precisa configurar isso para que o VS Code, PyCharm, a sua IDE, consiga entender qual instalação de Python, qual desses ambientes é para ela estar rodando quando vocês quiserem rodar código.

**[00:47]** Então eu vou partir de novo aqui das nossas pastinhas de projetos, eu vou abrir o VS Code, eu vou vir aqui em File, Open Folder e aí eu vou abrir a pasta, por exemplo, do projeto B. Vou selecionar essa pasta, então aqui já é a tela de boas-vindas, vou fechar aqui e vejam que aqui eu tenho o meu VM, o meu ambiente virtual, tem aquele mesmo arquivo de requirements, é como se eu tivesse começado um projeto do zero e aqui eu começaria escrevendo meus scripts. Então eu vou criar um novo arquivo, chamar ele de meu script.py, um arquivo de Python, e aqui dentro eu vou então importar o pandas e aqui print pd.version, para a gente ver a versão do pandas que está rodando aqui. Salvar esse script, vou rodar e vejam o que aconteceu, deu um erro agora de módulo não encontrado, o módulo pandas não foi encontrado.

**[01:37]** O que está acontecendo aqui? No ambiente que está rodando nesse momento não tem instalação de pandas, onde está instalado o pandas é dentro do ambiente virtual que eu criei na aula anterior. Então essa daqui é a origem de muitos dos erros que a gente tem e é onde vocês têm que cuidar, porque o que está dizendo qual interpretador de Python está rodando está aqui no canto da tela, tem uma pequena explicação aqui que está dizendo o caminho, c://programfiles.python.exe. Então se a gente clicar aqui, a gente vai ver que a gente está rodando do Python global, está dizendo aqui do lado global, e é aquela instalação que já tinha no computador que abrange todo o sistema. Vejam que aqui ele já dá a opção de criar um ambiente virtual, então se eu clicar aqui assim ele vai seguir por um passo a passo para criar do zero, mais ou menos como a gente fez na mão na aula passada.

**[02:24]** Existe a opção de botar o caminho do interpretador, se o VS Code não estiver identificando onde é que está o caminho, eu posso clicar aqui e escolher na mão, digamos assim, eu tenho que escolher o arquivo python.exe. Lembrando que dentro aqui do venv, se eu for venv scripts, tem aqui o python.exe, seria esse cara, mas além disso tem uma outra opção aqui que vocês devem ter percebido, que ele já tem aqui python3.11.4, venv, venv, e é justamente essa pasta aqui, a pasta venv scripts python.exe. Então o VS Code já percebe que tem um arquivo python.exe dentro do ambiente virtual aqui, e ele já está sugerindo que a gente possa utilizar ele. Então se eu clicar aqui, veja que agora mudou aqui embaixo, dentro do venv, e agora quando eu pedir para rodar aqui, vejam só, funcionou, está rodando dentro do ambiente virtual.

**[03:09]** Bom, esse daqui é um pequeno ajuste que vocês precisam ter, eu já recomendo quando vocês forem criar um projeto novo, abrir um projeto do zero aqui no VS Code, já passem por esse processo aqui, criem um ambiente virtual a partir daqui do VS Code, de forma que vocês já tenham tudo organizado, e ele já saiba que, ah, esse projeto aqui está vinculado nesse ambiente virtual, então não vai ter erro de rodar, não vai ter erro de instalação, de estar faltando uma dependência, porque ele já vai ficar configurado para entender que aquele projeto roda com esse ambiente virtual aqui. Bom, e no PyCharm, galera, funciona basicamente da mesma forma, então vindo aqui em File, Abrir, eu vou abrir um dos projetos então, vou aqui na pasta Meus Projetos e vou abrir, por exemplo, o projeto A dessa vez, na hora que eu abro ele pergunta se eu confio aquele projeto, vou dizer que sim, o VS Code também dá essa mesma pergunta, então é sempre bom a gente dizer sim, eu confio, porque pode ser que seja um código malicioso, coisas assim, mas como são projetos nossos, a gente pode marcar que a gente confia.

**[04:03]** Depois do PyCharm pergunta se é para abrir em uma janela separada, vou dizer para abrir na mesma janela. Então aqui eu estou no projeto, eu vou criar aquele mesmo script aqui então, novo script de Python, vou chamar aqui de Meu Script, agora eu vou importar aqui pandas spd e vou printar novamente, pd.version, a versão, e vejam que no PyCharm ele já reconheceu, na verdade, então se a gente botar aqui assim o cursor em cima, vocês vão ver que está dizendo ali que está no projeto A, vem o projeto, o script Python.exe, então o PyCharm foi um pouquinho mais esperto, ele já reconheceu que tem um ambiente virtual aqui, então provavelmente é esse cara aqui que eu quero usar para executar esse meu projeto, e agora é só eu rodar esse script aqui, como é o projeto A, vocês vejam que está na versão 2.2.2 do pandas.

**[04:50]** Mas caso eu não tivesse configurado aqui esse ambiente virtual, ou quisesse utilizar agora para esse projeto um outro ambiente em outro lugar, o que eu teria que fazer é clicar aqui, e aí vocês vão ver que tem a opção aqui de alguns interpretadores que ele reconheceu, ele está vendo aqui o desse ambiente virtual, e está vendo também o global de Python 3.11, mas eu poderia clicar aqui, adicionar um novo interpretador, local, e aqui ele dá algumas opções, então a primeira é para criar um ambiente virtual, mais ou menos o passo a passo que o VS Code também faria, e aqui ele dá a sugestão de onde botar esse ambiente, mas tem algumas outras opções, enfim, se vocês tiverem conda instalada, ou para utilizar o próprio interpretador do sistema global, também tem a opção aqui, e dessa forma vocês podem configurar, criar, gerenciar esses ambientes, através da interface do PyCharm também.

**[05:35]** Então em resumo é isso, galera, se vocês rodarem o comando de instalação de uma biblioteca, e perceberem que a instalação não está rodando no script, está dando aquele problema de módulo não encontrado, chequem isso, porque 99% dos casos onde isso acontece, esse é o problema. Então é isso, galera, eu quero passar agora em algumas outras aulas sobre outras questões dessas de importação de código, que eu espero que fiquem mais claras aqui, que vocês tenham menos dificuldade no futuro com esses conhecimentos. Vamos para a próxima aula.

---

← [Criando e ativando seu ambiente virtual](../m04-ambientes-virtuais/as22-m04-a02-criando-e-ativando-seu-ambiente-virtual.md) · [Quiz – Ambientes virtuais](../m04-ambientes-virtuais/as22-m04-a04-quiz-ambientes-virtuais.md) →
