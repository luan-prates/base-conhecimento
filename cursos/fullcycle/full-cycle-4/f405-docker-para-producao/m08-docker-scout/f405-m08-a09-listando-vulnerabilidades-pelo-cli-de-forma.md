---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 9
titulo: "Listando vulnerabilidades pelo CLI de forma resumida"
duracao: "02:08"
status: transcrita
conteudo_id: 16708
video_id: "bec819cd-7907-437d-9b3f-f25f7819be93"
temas: []
---

# Listando vulnerabilidades pelo CLI de forma resumida

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Listando vulnerabilidades pelo CLI](../m08-docker-scout/f405-m08-a08-listando-vulnerabilidades-pelo-cli.md) · [Usando a ferramenta online do Docker Scout](../m08-docker-scout/f405-m08-a10-usando-a-ferramenta-online-do-docker-scout.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos listar as vulnerabilidades, reportar, através de um formato mais simplificado, que pode ser útil enquanto nós estamos fazendo uma correção ou quero fazer uma análise mais simplória. Ao rodar o comando docker-scout quickview, podemos ter esse resultado. Eu vou rodá-lo com o "--help", Para mostrar que mesmo assim nós temos várias opções, é possível fazer filtragem de CVEs e até colocar políticas, que nós vamos ver daqui a pouco mais sobre isso. Mas, nós vamos fazer aqui o comando simples, usando o nestjs. Ele vai demorar, dependendo de vários fatores, mas, ó, pegou o Asbon.

**[00:55]** E aqui mostrou a imagem, QualDigest, as vulnerabilidades encontradas. E é importante ter a separação das vulnerabilidades da imagem base porque a imagem base já está incorporando essas vulnerabilidades na minha imagem. Basicamente, quase todas as vulnerabilidades estão vindo da imagem base. Tem uma crítica da minha e outras 13 altas que é alguma coisa que eu estou fazendo. ele tá usando a imagem base que é a 23 slim acabou sendo essa bookworm slim que acaba sendo derivada de um deb então isso aqui é interessante porque eu já sei logo de cara que é a mesma coisa de fazer aquele analyze e ter essa prévia aqui ele até mostra O mesmo resultado aqui em cima, mas claro que aqui ele está dando detalhes. Eu posso navegar por todos os pacotes e ver, tintim por tintim, do que eu tenho à disposição.

---

← [Listando vulnerabilidades pelo CLI](../m08-docker-scout/f405-m08-a08-listando-vulnerabilidades-pelo-cli.md) · [Usando a ferramenta online do Docker Scout](../m08-docker-scout/f405-m08-a10-usando-a-ferramenta-online-do-docker-scout.md) →
