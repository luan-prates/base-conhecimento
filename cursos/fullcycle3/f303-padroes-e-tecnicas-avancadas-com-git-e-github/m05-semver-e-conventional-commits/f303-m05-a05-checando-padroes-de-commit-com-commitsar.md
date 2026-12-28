---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "SemVer e Conventional Commits"
aula: 5
titulo: "Checando padrões de commit com commitsar"
duracao: "04:11"
status: transcrita
conteudo_id: 6789
video_id: "22805f62-a577-49c3-8334-9299d73574cb"
temas: []
---

# Checando padrões de commit com commitsar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [SemVer e Conventional Commits](f303-m05-semver-e-conventional-commits.md)

← [Trabalhando com commitlint](../m05-semver-e-conventional-commits/f303-m05-a04-trabalhando-com-commitlint.md) · [Commitando com Commitizen](../m05-semver-e-conventional-commits/f303-m05-a06-commitando-com-commitizen.md) →

## Transcrição revisada pela plataforma

O domínio do commitsar mudou para o seguinte: https://commitsar.aevea.ee

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Esse vídeo eu estou gravando pra você porque provavelmente nós vamos usar essa ferramenta mais pra frente quando nós formos falar, inclusive, de integração contínua. Mas esse camarada vai servir, inclusive, pra você fazer algum check local em relação à padronização dos seus commits e se os seus commits estão seguindo o Conventional Commits. Por que eu estou dizendo isso? Porque é o seguinte, essa ferramenta basicamente, ela pega o histórico dos seus commits e verifica se todos ali estão em compliance em relação ao Commit ao Conventional Commits. Essa ferramenta ela chama de Commitsar É bem fácil rodar porque de forma geral você pode usar o Docker pra rodar ela. Ela até sugere, a forma mais fácil de você usar esse camarada é utilizando o Docker, inclusive.

**[00:52]** E eu quero mostrar isso aqui pra você É bem simples, é bem rápido e, sem dúvidas, vale muito a pena. Então, a parada é o seguinte, é algo bem simples, mas eu vou aqui, esse é o site, commitsar.tech depois que você acessa aqui, barra docs, você vai cair nessa tela aqui, e se você clicar aqui em Docker, ele vai passar o comando Docker que você vai usar pra rodar esse camarada. Mas tem uma pegadinha que, pelo menos pra mim, eu tive que olhar como que eles fizeram o Dockerfile deles, pra tentar entender o porquê não estava funcionando o local, inclusive, na minha máquina. Eu vou copiar esse cara aqui, e vou utilizar baseado no exemplo anterior que a gente fez, em relação ao commit.

**[01:38]** Então, o que acontece é o seguinte, eu vou rodar esse comando que eles colocam se você perceber, ele está dando um run-rm, pra ele não ficar criando containers na sua máquina o tempo inteiro e aqui, basicamente, ele está gerando um volume, compartilhando o volume da sua máquina com o volume do container pra que? pra que ele consiga rodar o comando dele, e você vai perceber que se você der um enter, ele vai falar que tem erro ele falou o seguinte alguns erros foram encontrados aqui, e deu ruim mas a realidade é que você tem que informar pro binário dele qual que é o local que você está querendo que ele verifique então você vai rodar esse comando e vai passar o nome do binário, que é commitsar, e vai dar um ponto, aqui, final e quando você fizer isso o que vai acontecer ele vai pegar todos os commits que eu já fiz e vai verificar se esses meus commits, eles estão aí seguindo um padrão correto olha só que interessante, ele pegou aquele meu commit passado que eu fiz, e ele falou que todos os commits que eu realizei aqui estão compliant em relação a parte do conventional commit então essa também é uma outra forma de você verificar se as mensagens de commits que foram utilizadas por você, estão aí de acordo, então isso vai ajudar muito também, você verificar e o mais bacana disso é o seguinte vamos imaginar que você tem um amigo

**[03:18]** e esse amigo, ele não dá a mínima para as mensagens de commit e daí esse cara, ele vai criar a pull request na hora que ele cria a pull request lá no seu repositório o que vai acontecer você vai rodar o processo de integração contínua, a gente vai falar isso depois, a gente roda esse camarada aí e o processo vai barrar o software do seu amigo que não segue padrão de commit, e daí ele nem vai conseguir iniciar o processo da pull request ele vai ter que ajustar o nome do commit dele para conseguir botar código aí no seu repositório então isso aí é muito bom, a gente vai ver isso mais pra frente mas saiba que existem ferramentas que vão te ajudar em relação a isso maravilha, um grande abraço pra você e a gente se fala

---

← [Trabalhando com commitlint](../m05-semver-e-conventional-commits/f303-m05-a04-trabalhando-com-commitlint.md) · [Commitando com Commitizen](../m05-semver-e-conventional-commits/f303-m05-a06-commitando-com-commitizen.md) →
