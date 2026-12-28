---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 2
titulo: "Dockerfile"
duracao: "05:07"
status: transcrita
conteudo_id: 18944
video_id: "d0ec534c-7745-4356-b53a-d255505278e2"
temas: []
---

# Dockerfile

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Conceitos](../m03-build-automatizado/f425-m03-a01-conceitos.md) · [Registry](../m03-build-automatizado/f425-m03-a03-registry.md) →

## Transcrição

**[00:00]** Bom, e agora a gente vai colocar um exemplo prático aqui do que é um Dockerfile bom e do que é um Dockerfile ruim. No código Java, nas nossas aplicações Spring, geralmente a gente modifica muito o código e muda pouco as dependências. O que a gente está fazendo? Então a gente está declarando uma imagem, a gente cria o diretório e a gente copia todo o nosso projeto. Dependências, arquivo POM, código e coloca dentro do nosso container. Depois a gente vai e executa um comando run com mvn run package, ou seja, onde ele vai gerar o pacote. Só que aqui, nesse caso, cada vez que eu altero um arquivo, seja de código, de infraestrutura, ou até mesmo adiciono uma dependência, ele vai executar todo o nosso build do zero, ou seja, ele vai pegar...

**[00:52]** e vai fazer download de todas as nossas dependências novamente. Ou seja, a gente vai perder uns bons minutos aqui baixando a dependência do zero em cada modificação que a gente faz no código. Por outro lado, no nosso exemplo, o que a gente faz? Antes da gente começar a executar o nosso pacote, a gente pega e copia o nosso arquivo POM. Baseado naquela nossa regra que a gente comentou no slide anterior, o que muda pouco vem primeiro, aqui a gente está copiando o nosso arquivo POM. Ou seja, a gente está garantindo aqui, dentro das nossas instruções, que enquanto esse arquivo POM não for alterado, ele não precisa baixar novas dependências. E salvou e copiou o nosso arquivo POM, aí sim a gente copia o nosso arquivo do código fonte.

**[01:41]** Aí a gente copia o nosso código. Por quê? Enquanto a gente vai modificando o nosso código, as etapas anteriores, essa estrutura de arquivo, a esse diretório source, que não foram sofrendo alterações, eles não são modificados. Ou seja, a gente guarda em cache, a gente guarda ali essas etapas que ainda não foram modificadas. Isso garante para a gente mais velocidade no nosso processo de build e garante que a gente não perca tempo reexecutando ações que não precisam ser refeitas. Porém, tudo aquilo que está depois de copy do nosso diretório source também será refeito. que é aquela nossa validação. Aqui no Dockerfile é tudo feito no processo cascata, ou seja, o que vem primeiro e é modificado afeta todos os passos que vêm abaixo.

**[02:34]** Bom, e como que vai ser feito o nosso Dockerfile? Bom, aqui está um exemplo de como a gente vai construir o nosso Dockerfile dentro da nossa aplicação Java Spring Boot. E aqui a gente faz o quê? Primeiro, o nosso comando sempre... a gente vai declarar o FROM. Aqui no FROM, a gente está pegando uma outra imagem para ser a nossa imagem base. Se a gente não fosse utilizar uma imagem que já existe, aqui a gente vai precisar instalar o Maven, instalar o Java, criar toda uma estrutura que a gente já tem lá no nosso diretório, lá no Docker Hub, para poder utilizar o nosso Java. E aí depois que a gente pega essa imagem base, A gente começa a dar instruções, ou seja, A gente começa a criar as nossas camadas dentro do nosso container.

**[03:20]** A gente cria o diretório .app, aqui aquele passo que a gente comentou de primeiro copiar as dependências, garantir que as dependências sempre vão estar lá, a não ser que a gente inclua novas dependências. Depois a gente vai lá, adiciona o código fonte e aí sim a gente gera o nosso pacote. Depois, no próximo passo, a gente vem e cria, utiliza uma outra imagem base, que é o Eclipse JRE. Aqui a gente só está pegando o ambiente de execução. E aí a gente copia novamente, cria o diretório de aplicação dentro do nosso container, faz a cópia do nosso build, jogando o conteúdo da pasta target para dentro do nosso diretório, a nossa app dentro do nosso diretório.

**[04:09]** E a gente expõe a nossa aplicação na porta do container. Depois que a gente copia os arquivos para dentro do nosso container, a gente expõe a nossa app através da porta 8080, utilizando o comando expose. Depois da gente definir qual a porta que a gente vai usar, a gente coloca um comando para executar a nossa aplicação. E através disso a gente usa... O comando entrypoint, onde a gente está declarando ali o java, menos jar e qual é a app que ele tem que executar. Agora a gente vai fazer o build e o run local da nossa imagem. Ou seja, a gente vai criar a nossa imagem local, a gente vai subir o nosso container e a gente vai testar acessando o localhost 8080 para testar a nossa aplicação.

**[04:58]** Esse é o mesmo artefato que a gente vai publicar em produção depois. Agora partiu para a parte prática.

---

← [Conceitos](../m03-build-automatizado/f425-m03-a01-conceitos.md) · [Registry](../m03-build-automatizado/f425-m03-a03-registry.md) →
