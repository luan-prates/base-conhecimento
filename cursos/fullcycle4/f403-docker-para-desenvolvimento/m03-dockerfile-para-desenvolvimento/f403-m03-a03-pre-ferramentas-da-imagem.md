---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 3
titulo: "Pre-ferramentas da imagem"
duracao: "04:56"
status: transcrita
conteudo_id: 14675
video_id: "fd20e505-dc3d-44ef-bdaa-9d76e6cb24bd"
temas: []
---

# Pre-ferramentas da imagem

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Escolha da imagem FROM](../m03-dockerfile-para-desenvolvimento/f403-m03-a02-escolha-da-imagem-from.md) · [Determinando um usuário padrão](../m03-dockerfile-para-desenvolvimento/f403-m03-a04-determinando-um-usuario-padrao.md) →

## Transcrição revisada pela plataforma

#### Uma das primeiras coisas que podemos pensar para um Dockerfile de desenvolvimento é quais ferramentas serão instaladas na imagem. Já foi mencionado que, em desenvolvimento, não se prioriza o tamanho da imagem, mas ela deve ser rápida e segura. É importante sempre recordar essa lição.

As ferramentas podem ser qualquer coisa necessária para desenvolver, debugar ou testar a aplicação. Ter essas ferramentas instaladas desde o início facilita seu uso, embora seja possível acessar o container existente via usuário root e instalar o que for necessário; contudo, é preferível que já estejam todas instaladas.

Para a imagem que estamos construindo para a aplicação Node, será necessário incluir o curl, que pode ser útil para realizar testes de chamadas HTTP dentro do container, e também o NodeMon, uma ferramenta que monitora as mudanças no código e reinicia automaticamente o servidor web criado com o Node. Essa ferramenta é muito útil para desenvolvimento, pois, sempre que um arquivo for salvo, o NodeMon reinicia o servidor e disponibiliza a aplicação novamente.

Portanto, serão instaladas ambas as ferramentas nessa imagem. Inicialmente, é executado o comando "run apt update", pois será necessário posteriormente executar "apt install -y curl". Deve-se sempre lembrar que essa imagem não vem com o repositório dos pacotes ou com o gerenciador de pacotes atualizado, sendo necessária a atualização para que o curl seja encontrado. O parâmetro "-y" é importante para que a instalação não solicite confirmação durante o build. Esse procedimento poderia ser realizado em duas linhas sem prejuízo.

A questão é que, ao utilizar dois comandos RUN no build, conforme o conceito de layers da imagem, serão criados dois layers. Quanto mais layers houver, maior será o espaço ocupado pela imagem. Embora isso não represente um problema para desenvolvimento, é fundamental compreender como as coisas funcionam internamente. Assim, sempre que possível, deve-se agrupar os comandos RUN. Nem sempre isso é viável, mas recomenda-se fazê-lo sempre que possível.

O mesmo raciocínio se aplica ao NodeMon. Poder-se-ia executar "npm install -g" para disponibilizar a ferramenta globalmente, ou "npm install -g NodeMon"; entretanto, essa instrução pode se tornar extensa e dificultar a leitura e compreensão do que está ocorrendo, sendo recomendável o uso de múltiplas linhas para melhorar a legibilidade do arquivo.

Uma boa prática é inserir uma barra ao final dos comandos para dividir as linhas. Dessa forma, está concluída a preparação das ferramentas necessárias. Muitas vezes, esse procedimento pode ser mais complexo, dependendo da aplicação, exigindo a execução de um RUN seguido de um COPY ou mesmo de outro RUN por algum motivo. Essa complexidade se evidencia durante o processo de instalação. Não se deve ter o rigor excessivo de esperar perfeição, mas é fundamental saber que menos comandos no Dockerfile resultam em uma imagem menor, o que beneficia o processo de trabalho.

Então, vamos executar um comando docker build -t "minha imagem node" e utilizar o parâmetro -f, já que estamos utilizando um arquivo que não é o padrão Dockerfile, mas sim um Dockerfile dev.

Executaremos o comando para confirmar se tudo ocorreu conforme esperado. Inclusive, é possível que haja cache de outra imagem, o que pode aumentar o tempo de execução. Podemos utilizar também o parâmetro no-cache para forçar o download dos pacotes novamente. É recomendável realizar o build para identificar possíveis erros. Essa etapa será cacheada, pois o processo utiliza camadas (layers) para recriar a estrutura de arquivos.

Embora este curso não se destine a abordar esse tópico em detalhes, observe o comando docker save seguido do nome da sua imagem; esse comando gera um arquivo tar que permite visualizar as camadas geradas.

Com isso, temos tudo o que é necessário. Embora a imagem seja simples, o conceito já foi transmitido. Continuemos com essa jornada. Até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Uma das primeiras coisas que podemos pensar para um Dockerfile de desenvolvimento é quais ferramentas vamos instalar na imagem. Já falamos que em desenvolvimento não nos preocupamos muito com o tamanho da imagem, mas ela deve ser rápida e segura. Vamos sempre lembrar dessa lição. As ferramentas podem ser qualquer coisa que você precisa para poder desenvolver, debugar ou testar a aplicação. Já ter essas ferramentas instaladas facilita o seu uso, apesar de que podemos acessar o container existente via usuário root e instalar o que for necessário, mas é bom já ter tudo instalado. Vamos imaginar que para essa imagem que nós estamos construindo ali para a aplicação Node, nós vamos precisar do curl, pode ser útil para poder fazer testes de chamada HTTP dentro do container, mas também vamos precisar do NodeMon, que é uma ferramenta que vai monitorar as mudanças no código e reiniciar o servidor web que a gente levantaria ali com o Node automaticamente, é uma ferramenta muito útil para desenvolvimento todas as vezes que a gente salvar um arquivo, o Node automaticamente. É uma ferramenta muito útil para desenvolvimento. Todas as vezes que a gente salvar um arquivo, o Node.mon vai reiniciar o servidor e disponibilizar a aplicação novamente.

**[01:12]** Vamos então instalar as duas ferramentas nessa imagem e nós vamos precisar dessas duas ferramentas. Então eu faço o comando run apt update primeiro porque eu vou precisar fazer um apt install menosy curr". A gente tem que sempre lembrar que essa imagem não vem com o repositório dos pacotes, do gerenciador de pacotes padrão atualizada, então eu preciso atualizar porque senão não vai encontrar o curr. O "-y curr é importante porque ele não pode perguntar se a gente quer instalar ou não porque isso tem que passar ali no build, tá? Eu poderia fazer isso aqui em duas linhas? Sim, isso aqui não tem nenhum problema, tá? A questão é que quando eu coloco dois runs, na hora que eu faço o build, naquele conceito de layers da imagem, nós vamos ter dois layers.

**[02:04]** conceito de layers da imagem, nós vamos ter dois layers. Quanto mais layers, mais essa imagem ocupa de armazenamento. Maior ela é. Isso não é um problema para desenvolvimento, mas a gente já quer aprender como as coisas funcionam por trás. Então, sempre quando você puder juntar comandos runs, junte. Nem sempre é possível, mas faça isso, tá? A mesma coisa serviria para o NodeMon, poderia justamente fazer aqui o meu npm install menos g para ficar disponível globalmente fazer o npm install menos g NodeMon poderia fazer isso aqui, mas eu posso fazer mais um i e claro que aqui vai ficando muito grande, difícil de ler e entender o que está acontecendo, eu posso trabalhar multilinha melhorando a legibilidade do meu arquivo. Então uma boa prática normalmente é fazer com que a gente coloque essa barra aqui no final desses dois is. Pronto. Então está aqui a preparação das ferramentas que eu necessito. Muitas vezes isso aqui pode ser mais complexo, dependendo da sua aplicação, você tem que fazer um run, depois faz um copy, ou depois desse run tem que fazer um outro run por algum outro motivo.

**[03:15]** Você vai acabar percebendo isso na hora que você fizer ali as instalações. Não tenha já o preciosismo de achar que isso vai ficar perfeito, mas a gente tem que saber sempre que menos comandos no Dockerfile, menor a imagem e vai ficar melhor também para a gente poder trabalhar. Então vamos fazer aqui pelo menos um docker build menos t, minha imagem node, ponto, e eu tenho que passar um menos f, obviamente porque agora é um arquivo que não é um dockerfile, mas é um dockerfile dev. Então eu vou passar aqui e vamos ver se deu tudo certinho. Inclusive, acho que eu já tinha um cache aqui de alguma outra imagem. Obviamente ele demoraria um pouco mais.

**[04:02]** Eu poderia passar também o no cache para ele fazer tudo de novo. E agora vai forçar com que ele baixe os pacotes. É sempre bom que a gente faça o build ali para ver se não tem nenhum errinho. Então essa parte toda vai ser cacheada. Sempre ele faz isso através das camadas. E ele, nesses layers, acaba gerando novamente toda a estrutura de arquivos. Não é intuito desse curso passar isso, mas dê uma olhadinha no comando, faça um comando docker save, mais a sua imagem, depois ele vai gerar ali um tar, e veja o que ele vai gerando ali nas camadinhas para você poder ver. Show de bola, pessoal. Então já temos aqui o que é necessário.

**[04:49]** É bem simples essa imagem aqui, mas a ideia já foi passada. Então vamos continuar essa saga. É isso aí e até a próxima.

---

← [Escolha da imagem FROM](../m03-dockerfile-para-desenvolvimento/f403-m03-a02-escolha-da-imagem-from.md) · [Determinando um usuário padrão](../m03-dockerfile-para-desenvolvimento/f403-m03-a04-determinando-um-usuario-padrao.md) →
