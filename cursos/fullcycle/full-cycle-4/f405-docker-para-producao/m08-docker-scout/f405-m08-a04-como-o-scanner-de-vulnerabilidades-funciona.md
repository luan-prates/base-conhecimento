---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 4
titulo: "Como o scanner de vulnerabilidades funciona"
duracao: "07:17"
status: transcrita
conteudo_id: 16703
video_id: "4020fdc4-a1c7-4da6-b4d1-5c783f9965ca"
temas: []
---

# Como o scanner de vulnerabilidades funciona

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Instalação e formas de usar o Docker Scout](../m08-docker-scout/f405-m08-a03-instalacao-e-formas-de-usar-o-docker-scout.md) · [Primeiro contato com as vulnerabilidades usando o Docker Desktop](../m08-docker-scout/f405-m08-a05-primeiro-contato-com-as-vulnerabilidades-usando-o.md) →

## Transcrição

**[00:01]** Nesta aula nós vamos entender como funciona o escaneamento de vulnerabilidades, porque isso vai deixar transparente o que o Scout está fazendo. Vai até te ajudar a criar imagens mais transparentes, porque quanto mais transparente for a imagem, mais fácil a identificação dos componentes, mais componentes vão ser identificados e mais vulnerabilidades vão ser encontradas, e mais seguro vai ser a nossa imagem. Quando o scanner do Scout começa, a primeira coisa vai ser ele identificar qual é a distribuição que está ali na imagem, qual o sistema operacional. Então, ele utiliza alguns arquivos, ele tenta fazer ali um cat no etc.os.release ou no etc.lsb.release, etc.alpine.release. Ele tenta encontrar de várias formas, porque aí ele vai saber se é um Alpine, se é um Debian, ou se é outra distribuição, se é o Windows, A partir disso, eu consigo saber qual é o gerenciador de pacotes, se é o Debian, vai ser o APT, se é o Alpine, vai ser o APK. Então, eu vou conseguir encontrar tudo o que foi instalado com esses gerenciadores de pacotes e as suas devidas versões para aí fazer a busca. Então, quando ela identifica isso, ele delimita a estratégia de busca para chegar lá no banco de vulnerabilidades e ver se aquelas dependências encontradas têm alguma vulnerabilidade.

**[01:43]** De um certo ponto, o scanner passa mais tempo escaneando metadados e dados em texto do que às vezes a gente imagina o escaneamento num binário vendo alguma coisa. Isso é mais um antivírus. O scanner não faz isso. Depois, ele identifica esses pacotes, como nós dissemos. Se é um APK, ele tem ali um etc.apk, a lib.apk. Se é o apt, tem o varcache.apt.archives. Enfim. Então, também ele identifica essas vulnerabilidades. Aqui no sistema operacional, ele consegue pegar pacotes primordiais que não foram instalados também por esses gerenciadores e também eles podem ter algum registro de vulnerabilidade.

**[02:40]** Aí parte para os arquivos de dependência do nosso projeto. Ele vai buscar package.json, package.loc, requirements.txt, aquele pyproject.toml do Python também, composer.json do PHP, gradle, maven ali do Java, enfim. Dependências das linguagens de programação. Então, se ele acessa esses arquivos, ele tem acesso aos nomes e às versões. Mais uma vez, ele vai lá no banco de vulnerabilidades e vê se aquela versão que está ali no arquivo tem alguma vulnerabilidade. E também ele é capaz de acessar metadados de binários. Isso vai mais para linguagens como Golang, Rust, C++. Então ele acessa o binário.

**[03:39]** Os metadados que estão presentes ali são rastreados com componentes e coisas que estão dentro desses binários. Mais uma vez, as informações são rastreadas no banco de dados. Uma vez feito isso, ele analisa As vulnerabilidades encontradas, determine scores, puxa tudo e cria esse relatório de segurança. Às vezes eu posso ter zero vulnerabilidades ou não. Não tem vulnerabilidades? Imagem segura, mas também ele mostra um relatório totalmente zerado. Se tem vulnerabilidades, ele vai tentar, isso nem sempre é possível, ele vai tentar dar recomendações já mastigadinhas para que você possa fazer as suas correções em atualizar a imagem base, atualizar dependências, fazer patches específicos, ou de um certo modo, você vai ter as informações, ah, que tem certa dependência do Node.js que está desatualizada. Você sabe qual é a versão que foi afetada e você pode usar o próprio NPM, o seu gerenciador de pacotes da sua linguagem que provavelmente já vai ter um comando ali para poder fazer a atualização e você vai ter que fazer os seus testes. Portanto, o processo se dá dessa forma. Então quando nós olhamos Para esses quatro pilares, detecção de sistema operacional, detecção dos pacotes do OS, arquivos de dependência e metadados de binário, nós já percebemos que essas informações têm que estar transparentes. Se eu estou instalando alguma coisa, seria bom instalar via um gerenciador de pacote, porque aí já é facilmente identificável.

**[05:32]** Inclusive tem uma palestra que eu recomendo que vocês assistam, que fala justamente sobre esse bypass que nós podemos fazer. A palestra tem dois anos. O DockerScout é uma das ferramentas analisadas, tem outras também. As ferramentas melhoraram, mas elas não são perfeitas. Nós podemos fazer algumas artimanhas, vamos dizer assim, pra que... o scanner fique confuso ou não consiga identificar algumas coisas. Eu posso mudar o conteúdo que está em os-release de uma imagem alpine e colocar um debian. Na verdade, faria sentido colocar o contrário. Uma imagem debian tende a ter mais vulnerabilidades que a alpine, por causa do número de pacotes presentes. Então, eu poderia pegar uma imagem debian E editar é o arquivo. Esse arquivo é um arquivo de texto. Jogando ali como alpine. O scanner, então, opa, é alpine. Aí ele não iria encontrar nenhuma dependência, tá seguro. Então, isso é muito perigoso. Nós temos que tomar cuidado com essas questões e entender como isso funciona por debaixo dos panos até desmistifica essa ideia de que a ferramenta é perfeita. Não, é uma ferramenta que auxilia, mas que vai evoluindo ao longo do tempo, mas que tem várias falhas também.

**[06:54]** Ter ciência disso nos ajuda até a achar que ela resolveu todos os problemas que nós temos em uma imagem. E não é assim. Não é só o Docker Scout que vai ser a solução completa para que você evite que tenha vulnerabilidades dentro do seu software.

---

← [Instalação e formas de usar o Docker Scout](../m08-docker-scout/f405-m08-a03-instalacao-e-formas-de-usar-o-docker-scout.md) · [Primeiro contato com as vulnerabilidades usando o Docker Desktop](../m08-docker-scout/f405-m08-a05-primeiro-contato-com-as-vulnerabilidades-usando-o.md) →
