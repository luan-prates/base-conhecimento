---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 7
titulo: "Arquitetura"
duracao: "08:19"
status: transcrita
conteudo_id: 19089
video_id: "6b18199e-33e8-4ad8-a2a5-e8eed65ec8f3"
temas: []
---

# Arquitetura

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Instalação](../m01-helm-na-pratica/f424-m01-a06-instalacao.md) · [Artifact Hub](../m01-helm-na-pratica/f424-m01-a08-artifact-hub.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Me vendo de volta, e essa vai ser a nossa última aula aqui no módulo 1, e a gente vai estar passando um pouquinho sobre arquitetura e fazer um resumo do que a gente aprendeu aqui nesse módulo. Então, avançando aqui no nosso slide, bom, agora que você sabe o que é o Helm, e principalmente os seus principais benefícios e limitações, bem como é o caso de uso também, quando você deve estar utilizando ele, ou você dá preferência para o uso, da versão nativa do Kubernetes, com o Customize e assim por diante. A gente vai dedicar agora uns minutos discutindo os diferentes componentes que estão envolvidos dentro do Helm. Então, aqui, no nosso diagrama, como exemplo, vamos imaginar você como SRE, um desenvolvedor, gostaria de instalar certas aplicações que vão ser compostas por um conjunto de manifestos do Kubernetes, como a gente já aprendeu.

**[00:56]** Tem que ter um repositório ali, um cluster de desenvolvimento, um ambiente de produção, né? Então, o desenho aqui, ele serve para ilustrar isso, né? Então, aqui a gente vai ter o mesmo cluster nos três ambientes. Então, todo o cluster ali do Kubernetes, ele é construído em uma API. E nós, como desenvolvedores, temos que ter instalado ali o client do Helm, no caso, o Helm CLI. E isso foi como a gente viu na aula anterior, né? A gente fez a instalação dele. Basicamente, o Helm CLI, é uma linha de comando, né? Para o Helm, ele serve como um cliente para poder executar essas operações de deploy, upgrade, rollback, fazer install, delete. E não só isso, né? Como também o push, pull, como a gente viu na nossa aula anterior.

**[01:46]** Então, é uma interface de programação por linha de comando. Portanto, se a gente quiser empacotar um chart ou instalar, a gente precisa fazer o uso primeiro do CLI, desse cliente, do Helm, que interage diretamente com a API, tanto do Kubernetes, quanto a do nosso repositório. Então, para a gente executar o alias no terminal, isso fará com que o Helm, ele... ele se comunica, ele tem esse conhecimento de quais são as APIs do Kubernetes, então, rodando em um cluster local, ou você tendo ali o kubectl configurado para pegar no cluster diretamente, ele vai fazer a instalação das nossas releases, então, o que é um grande diferencial que ele tem é que a gente pode estar automatizando via CI/CD, pipeline de CI/CD, onde a gente consegue estar automatizando tanto o install, quanto o test, o update, o delete.

**[02:45]** Então, isso facilita muito ter esse conhecimento. É importante, né? De como ela funciona. Nessa reunião, muitas vezes, a gente quer aproveitar as diferenças públicas ou até mesmo privadas, que é o mais comum e é o padrão do mercado, né? A gente acabar utilizando mais repositórios privados, por conta do compliance da empresa, segurança. Às vezes, até mesmo para poder colocar componentes que são Chave para a comunicação dos serviços, Né? Na empresa que eu trabalho hoje, é muito comum a gente trabalhar dessa forma. A gente tem... uma base e a gente reaproveita essas imagens para poder subir as aplicações sem tantas configurações. E é aqui que entram os comandos para repositório aqui no uso do Realm CLI. Então, além da gente fazer esse gerenciamento do cluster, a gente consegue também estar fazendo a interação com o nosso repositório.

**[03:35]** Óbvio, tem outros comandos, como fazer a deleção também. Aqui é só mais alto nível, que seria o push e o pull, que seria para a gente enviar. E outros que a gente está buscando esses charts. Então, até um exemplo, eu consigo estar fazendo gerenciamento de múltiplos repositórios. Na aula anterior, a gente atualizou, incluiu o da Bitnami, mas a gente poderia estar colocando vários outros. E isso, por padrão, ele acaba comprimindo com um arquivo .gz, .tgz, que é um arquivo de índice. Ele vai fornecendo informações para o Helm, sobre os diferentes charts armazenados naquele repositório. Então a gente pode ter múltiplas versões. Então é esse índice que vai guiar para que o Realm consiga baixar a versão que a gente precisa e conseguir localizar em diversos repositórios.

**[04:28]** A gente pode adicionar repositórios também locais ou então esses remotos, como a gente fez na aula anterior. E o legal é que assim que a gente adiciona e atualiza, ele vai armazenar algumas informações desses repositórios em cache e para cada um desses charts que foram publicados na nossa máquina local para facilitar. Então, vai ser uma forma mais eficiente. Então, toda vez que você for baixar de novo, instalar o mesmo pacote, quando ele criou esse cache local, ele não precisa sair da sua máquina e ir lá e baixar novamente as informações. Opa, acabei passando aqui sem querer. E aí, como eu comentei também anteriormente, como a gente consegue estar automatizando via CLI, via CI e CD, então é um procedimento também muito comum, a gente pegar o GitHub App, o GitHub CLI ou o próprio Gens, fazer a instalação desse componente, ou pegar uma imagem que já tenha instalado e começar a fazer essa interação com o nosso texto.

**[05:35]** No projeto que eu trabalho hoje, a gente tem uma arquitetura totalmente em Kubernetes e a gente utiliza o Helm Chart justamente dessa maneira. Então toda vez que a gente faz um deploy, a gente faz um empacotamento da última versão da aplicação, cria-se o chart e a gente implanta lá na própria esteira, no processo de mudança, que é a versão que ele precisa fazer o deploy. E assim a esteira libera, pega essa versão, vai lá no repositório e busca essa última versão do chart, e faz o deploy em um ambiente de produção. Bom, no próximo estágio, mesmo a gente falando aqui de um cenário mais abstrato, Não entrando muito à mão na massa, Colocando o frango na esteira, mas a gente viu os comandos na aula anterior, A gente consegue também, Aqui para o diagrama, Ter a visão geral da arquitetura, como o Helm trabalha. Então, A gente não precisa entrar necessariamente dentro de todos os componentes, Mas basicamente a gente consegue ter aqui a visão De como ele trabalha via interface de programação.

**[06:48]** Então, quem está começando agora sobre programação ou SRE, É muito comum a gente trabalhar sobre as APIs, Essas interfaces de programação. Então, o Helm consegue entender as do Kubernetes, Como também consegue ali entender as dos expositores, Porque tem um padrão ao qual ele trabalha. É bom, eu acho que por enquanto é isso. Acho que um ponto muito importante é reforçar essa questão aqui do pacote. Você encontrará sempre, sempre, sempre será uma extensão. TGZ, você não vai conseguir instalar um tar, um zip, não. Sempre tem que ser nesse formato que é específico. Então, toda vez que você gerar um pacote do seu chart, Ele vai gerar esse arquivo e vai ser por meio Dele que você vai fazer tanto o install, Quanto vai fazer o upgrade, ou vai estar fazendo o rollback com a versão anterior, Que estava lá mais estável.

**[07:48]** Eu acho que no geral é isso, para a gente passar. Ah, Acho que tem um outro comando que eu esqueci, Que é o install, que a gente consegue também desinstalar. Uma revisão por completo. A gente vai estar vendo mais agora nas próximas aulas no modo prático, Então a gente vai instalar, fazer o rollback, desinstalar e assim por diante. Por fim, espero que você tenha gostado dessa aula, Estou ensinando esse módulo aqui e eu te espero no módulo 2, Onde a gente vai estar se aprofundando mais na parte prática sobre o Helm Chart. Abraço!

---

← [Instalação](../m01-helm-na-pratica/f424-m01-a06-instalacao.md) · [Artifact Hub](../m01-helm-na-pratica/f424-m01-a08-artifact-hub.md) →
