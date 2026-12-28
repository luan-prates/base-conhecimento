---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 4
titulo: "Rodando mysql local com docker"
duracao: "03:07"
status: transcrita
conteudo_id: 8410
video_id: "74732eb2-28ea-4790-9625-8722ba2da798"
temas: []
---

# Rodando mysql local com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [Configurando os profiles do springboot](../m05-springboot-e-configuracoes/f330-m05-a03-configurando-os-profiles-do-springboot.md) · [Configurando o datasource de dev da aplicação](../m05-springboot-e-configuracoes/f330-m05-a05-configurando-o-datasource-de-dev-da-aplicacao.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje é uma dica rápida de como vocês vão configurar o MySQL local de vocês utilizando o Docker. Como você sabe muito bem, nesse microserviço de administrador do catálogo de vídeo, a gente utiliza um banco de dados e esse banco de dados é o MySQL. E no ambiente local, a gente vai utilizar uma instância com o Docker. Então, basicamente, vamos ver aqui na raiz do projeto, vamos criar um novo arquivo aqui, chamado docker-compose.yaml. E aí, eu já tenho aqui um arquivinho pronto, mas eu vou passar com vocês o que é cada detalhe desse arquivinho. Bom, vamos lá. Primeiro de tudo, a gente está dizendo que o arquivo está na versão 3.7.

**[00:45]** Então, essa é a versão de configuração aqui do Docker. A gente vai instanciar dentro de services todos os containers e o primeiro container é o container do MySQL e, por ora, é o único container. Aqui, eu estou dando um nome para o container, para que ele não fique aquele nome seguindo das pastas. Então, o nome do container vai ser adm-videos-mysql-mysql. A imagem vai ser a latest mesmo. O environment e as propriedades que a gente vai passar para o container. Então, a gente vai falar qual que é a senha do root, que a gente está utilizando em 1, 2, 3, 4, 5, 6 e qual é o database padrão que ele vai criar, o schema, que é o adm-videos. Depois, a gente passa uma flagzinha aqui só para o Linux, né, para ele ativar essa parte de segurança, de seguridade, algumas features e, por fim, as portas, né, que é basicamente, a gente está fazendo o bind da porta externa do container, 3.3.0.6, a porta do host, a qual a nossa aplicação vai conectar e essa porta está fazendo um bind para qual porta do container, que é a 3.3.0.6. Então, essa aqui é a padrão do mysql e essa aqui a gente poderia mudar, né, para, sei lá, 3.3.0.12 e aí na nossa aplicação ou em todos os clients que a gente for conectar, a gente usaria 3.3.0.12, que vai fazer um bind para 3.3.0.6 de dentro do container.

**[02:04]** Mas, como isso é indiferente, a gente vai deixar aqui 3.3.0.6 mesmo, então ele para ele e a gente está declarando uma nova network para o nosso container, que chama ADM Videos Network, ok? Então, se você for num terminal e executar docker compose, compose up-d, você provavelmente vai ver, vai criar aqui o seu container, né, como eu já tinha antes, ele acabou não baixando, se for a sua primeira vez, ele vai baixar a imagem e depois executar e aí o container vai estar disponível, né, você pode ver aqui, ó, no docker ps, ele está disponível e pronto para uso aqui na porta 3.3.0.6. Combinado? Isso vai ser importante para as próximas aulas. Então, é isso. Se você sentiu dificuldade, não entendeu muito bem do docker, a gente tem um curso exclusivo aqui na FullCycle explicando muito bem sobre docker, recomendo que você dê uma pausa e vá lá dar uma olhada no curso. Se você já conhece, tá tranquilo, vamos continuar daqui. Então, te vejo na próxima aula.

---

← [Configurando os profiles do springboot](../m05-springboot-e-configuracoes/f330-m05-a03-configurando-os-profiles-do-springboot.md) · [Configurando o datasource de dev da aplicação](../m05-springboot-e-configuracoes/f330-m05-a05-configurando-o-datasource-de-dev-da-aplicacao.md) →
