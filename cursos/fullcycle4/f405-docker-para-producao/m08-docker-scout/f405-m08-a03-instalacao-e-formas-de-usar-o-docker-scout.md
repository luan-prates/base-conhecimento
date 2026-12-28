---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 3
titulo: "Instalação e formas de usar o Docker Scout"
duracao: "04:31"
status: transcrita
conteudo_id: 16702
video_id: "e755de94-5187-4b86-bdaf-f3f80d4503d8"
temas: []
---

# Instalação e formas de usar o Docker Scout

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Como o Docker Scout funciona](../m08-docker-scout/f405-m08-a02-como-o-docker-scout-funciona.md) · [Como o scanner de vulnerabilidades funciona](../m08-docker-scout/f405-m08-a04-como-o-scanner-de-vulnerabilidades-funciona.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos entender como instalar e habilitar o Docker Scout no nosso ambiente. E também as formas de utilizá-lo, porque existem várias formas. A primeira forma e a mais prática é usando o próprio Docker Desktop, porque nós temos uma aba dedicada a ele. Então basta selecionar uma imagem, analisar, e vai ter uma interface gráfica com todas as informações. É muito mais amigável do que utilizar o Command Line. Mas uma vez que você tem o Docker Desktop também no Command Line, é possível fazer o Docker Scout como nós já usamos lá no capítulo anterior. Também nós podemos usá-lo com o Docker Engine.

**[00:46]** mas aí é necessário fazer a instalação como um plugin. Aqui na documentação existe um install que tem um curl bem simples e aí vai ser a mesma experiência que você tem com o Docker Desktop, digita Scout, tem uma série de opções. Nós podemos utilizá-lo também na infra da Docker, como um serviço. Basta vir aqui na sua conta. Tem um link para o Scout exatamente nessa parte aqui. Aí, ele mostra esse overview. Na verdade, tem uma página antes que ele te mostra um tutorial. Ela não é mostrada para mim porque eu já uso essa ferramenta. Aqui nós temos uma ferramenta que está conectada com o nosso Docker Hub. Então, ela analisa as vulnerabilidades das imagens, nos dá relatórios, tem configuração de políticas que está relacionada com aquela parte do Health Scores. Nós temos toda a gerência das nossas imagens, das suas vulnerabilidades e questões de segurança.

**[02:07]** nesse painel. Independente da forma de utilizar o Scout, se é aqui ou no Docker Desktop, ou até no Command Line, é necessário estar logado. Mesmo lá no Command Line, se você rodar docker-scout qualquer opção e não tiver feito o docker-login no terminal, ele vai pedir para que você faça o login, porque ele vai olhar qual o plano da Docker que a sua conta está relacionada. para ver o que você pode ou não fazer, porque nós temos features que somente planos pagos têm acesso. Aqui nos planos da Docker, na página de pricing, vamos entender quais são as permissões de cada plano. No plano 0800, que é o personal, na verdade todos os planos têm acesso ao Docker Scout.

**[03:02]** Nesse plano não pago, você tem acesso, mas só pode habilitar o Docker Scout para um repositório. Quando falamos sobre isso, significa na parte de integrations, ele já tem integração direta com o seu Docker Hub, você pode habilitar um repositório para que ele monitore automaticamente. Ou, se não for no Docker Hub, ele tem integração com outros, como Container Registry da Azure, Container Registry da AWS, enfim. Você tem direito a apenas um. Já no plano Pro, você tem visibilidade do Health Scores, nós vamos ver isso durante as aulas também, e aí já aumenta para dois repositórios.

**[03:54]** Já no plano team e business, não tem limitação de repositórios que podem ser escaneados de forma automática. Não tem nenhuma diferença, mas de forma geral, você pode usar o Docker Scout à vontade. É só essa integração com os serviços de cloud da Docker que aí você já tem essas restrições que somente os planos pagos podem fornecer. Então, isso aqui dá um overview de como nós podemos usar o Docker Scout com a nossa conta da Docker.

---

← [Como o Docker Scout funciona](../m08-docker-scout/f405-m08-a02-como-o-docker-scout-funciona.md) · [Como o scanner de vulnerabilidades funciona](../m08-docker-scout/f405-m08-a04-como-o-scanner-de-vulnerabilidades-funciona.md) →
