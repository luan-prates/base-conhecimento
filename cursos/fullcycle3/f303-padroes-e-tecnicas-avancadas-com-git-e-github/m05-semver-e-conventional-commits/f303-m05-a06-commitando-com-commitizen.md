---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "SemVer e Conventional Commits"
aula: 6
titulo: "Commitando com Commitizen"
duracao: "06:22"
status: transcrita
conteudo_id: 6790
video_id: "4fac9c25-86e8-4c46-bad5-b696fd28205d"
temas: []
---

# Commitando com Commitizen

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [SemVer e Conventional Commits](f303-m05-semver-e-conventional-commits.md)

← [Checando padrões de commit com commitsar](../m05-semver-e-conventional-commits/f303-m05-a05-checando-padroes-de-commit-com-commitsar.md) · [Questionário](../m06-questionario/f303-m06-a01-questionario.md) →

## Transcrição

**[00:00]** Fala aí pessoal! Seguinte, eu sei que muita gente, inclusive, não vai querer utilizar o Visual Studio Code para fazer os seus processos de commit utilizando aquele plugin do conventional commit. Sinceramente, eu não gosto muito inclusive de usar o Visual Studio Code para isso, então eu fiquei procurando por um tempo algumas ferramentas que me ajudassem a sempre estar em compliance em relação aos conventional commits. E existe uma das ferramentas que são as mais famosas, ela é chamada de commitzen. Essa commitzen, o que ela faz no final das contas? Ela gera meio que aquele plugin que a gente viu no Visual Studio Code, mas ali no terminal para facilitar sua vida e eu quero compartilhar um pouco com você aqui como que nós podemos fazer isso e você vai ver que realmente é bem simples. Então vamos lá, vamos dar uma brincada. Esse é o repositório, a commitzen barra cz aqui, barra cli, e aqui a gente tem alguns pontos que eu quero deixar bem claro pra você.

**[01:09]** Para fazer essa parada funcionar, você tem que deixar o seu repositório, algo que a gente chama de commitzen friendly. Eu vou mostrar isso pra você, como é que faz, você tem que dar um init e etc, mas o primeiro passo que você vai fazer aqui é dar um npm install menos g commitzen aqui pra você. Até rimou, npm install menos g commitzen pra você. Eu sou muito ruim com piada, mas beleza. Então eu vou dar um sudo aqui pra ele poder rolar o processo de instalação, mas eu já tenho instalado de qualquer forma. Então eu vou rodar aqui o meu processo pra ele instalar e prontinho. Atualizou inclusive o meu pacote. Agora que eu já tenho esse cara instalado de forma global aqui pra mim, primeiramente o que eu vou fazer é o seguinte, eu vou iniciar o meu repositório escrevendo assim commitzen init conventional changelog menos menos save dev, save exect.

**[02:13]** Então você copia essa parada, coloca aqui, e você vai iniciar o repositório utilizando esse padrão. Inclusive aqui agora ele até apitou a minha git extension aqui, se eu quisesse, se eu queria adicionar o meu NodeModules no meu .gitignore. Eu até vou dar um yes aqui pra ele deixar bonitão. E agora que o meu repositório está com esse padrão, vamos ver o que aconteceu aqui. Eu estou com o commit link, etc, package.json, o hooks, o config aqui, commitzen path, então ele passou aqui o endereço, tudo certinho, maravilha.

**[03:05]** Agora o que eu vou fazer aqui galera? Já que nós estamos já com esse padrão e ele colocou nesse padrão, nós vamos fazer a grande brincadeira. Quando a gente comita por padrão, o que nós fazemos? Normalmente a gente dá um git commit, mas você vai perceber que aqui agora a gente vai dar um git cz commitzen. Então vamos fazer o seguinte, eu vou dar um git add .gitignore Então se eu dar um git status aqui pra mim, você vai ver que eu tenho staged aqui o meu .gitignore. Agora o que eu vou fazer? Eu vou dar um git cz e olha só que maneiro. Olha só galera, ao invés de ele fazer o meu commit direto, ele vai perguntar qual é o tipo de commit que você vai querer fazer, legal? E aqui eu posso escolher os diversos tipos aqui pra eu conseguir trabalhar. Eu tenho diversas opções. Então isso que é importante para a gente se ligar. Vamos imaginar aqui que eu vou colocar um shore aqui e ele vai falar o seguinte, qual o escopo que você vai colocar isso aqui?

**[04:30]** Eu vou colocar um git por exemplo, que está dentro desse escopo. Escreva de forma curta e imperativa sobre o que você está falando e ele fala o número dos caracteres. E aqui, olha que maneiro, ele mostra quantos caracteres você já escreveu. Então aqui eu vou colocar o seguinte, em letra minúscula, add .gitignore in order to avoid node modules, legal? Vou dar um enter aqui pra mim. Ele vai perguntar, quer colocar uma longer description? Eu vou falar que não. Ele vai falar, tem alguma break in change? Eu vou falar que não também. Esse commit afeta alguma issue? Eu vou falar que não.

**[05:18]** O N está maiúsculo ali por padrão. E agora, olha só que maneiro, ele rodou meu commit link, para garantir que estava no padrão, legal? E ele fez o commit, normalmente, agora pra mim. Então galera, olha só, eu tenho o link para garantir que os meus commits não vão entrar no padrão errado e ao mesmo tempo eu tenho uma ferramenta que vai me guiar no processo de comitar a todo momento para evitar que eu fuja do padrão do Conventional Commit. Então essas ferramentas, eu não tenho dúvidas, elas valem ouro para te ajudar aí no dia a dia. Eu acho que nos dias que a gente já está hoje, não dá mais pra ignorar, não custa nada, é um comando que vai facilitar muito, mas muito mesmo, a sua vida.

**[06:11]** É isso aí, um grande abraço e até a próxima.

---

← [Checando padrões de commit com commitsar](../m05-semver-e-conventional-commits/f303-m05-a05-checando-padroes-de-commit-com-commitsar.md) · [Questionário](../m06-questionario/f303-m06-a01-questionario.md) →
