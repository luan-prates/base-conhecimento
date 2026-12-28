---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 5
titulo: "Configurando credenciais"
duracao: "06:47"
status: transcrita
conteudo_id: 14961
video_id: "b6b18463-fb7c-4e76-aa86-b4695a5322b2"
temas: []
---

# Configurando credenciais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Instalando as Ferramentas](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a04-instalando-as-ferramentas.md) · [Criando o primeiro Cluster no EKS](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a06-criando-o-primeiro-cluster-no-eks.md) →

## Transcrição

**[00:00]** Como eu adiantei na aula anterior, hoje nós iremos criar e configurar as credenciais para que as nossas ferramentas de command line consigam se autenticar na AWS. Se nós executarmos aqui qualquer comando, por exemplo, do AWS CLI, o comando AWS EC2 describe VPCs, nós teremos um erro, tá? Porque o AWS CLI vai buscar as credenciais, não vai encontrar essas credenciais e por isso não vai conseguir executar essa chamada à nossa conta. Então nós temos aqui enable to locate credentials. Para que a gente consiga fazer com que esse comando funcione, nós iremos criar um novo usuário na nossa conta, porém agora nós não vamos habilitar acesso ao console e nós vamos deixar esse usuário somente com acesso programático. Então é bem semelhante com o que nós fizemos ali quando nós criamos um usuário para nós acessarmos o console sem ser através do usuário root porém agora nós teremos um passo adicional que a criação de uma access kit então vamos lá vamos olhar isso aqui na prática né eu já estou aqui com o console da WS aberto tá deixa eu voltar aqui até a página inicial da WS para gente mostrar todos os passos aqui eu estou com o dashboard da WS na página inicial da AWS pra gente mostrar todos os passos, aqui eu estou com o dashboard da AWS na página inicial eu vou acessar IAM e eu vou acessar aqui users eu já tenho dois usuários, porém eu vou criar um novo usuário aqui com o nome de FC Deploy pode ser qualquer nome, eu vou escolher esse nome aqui, nós não vamos agora marcar a permissão pra usuário acessar o console, então nós vamos deixar aqui essa opção desmarcada e nós iremos clicar em Next.

**[01:30]** Nós podemos adicionar o usuário ao grupo, podemos copiar permissões de um outro usuário ou então atribuir as policies diretamente a esse usuário e é isso que eu farei. Então eu vou aqui marcar a opção de Administrator Access. É claro que você poderia escolher aqui uma policy mais restritiva, com menos permissões, mas para facilitar aqui e simplificar a nossa vida, eu vou escolher Administrator Access, beleza? Eu vou aqui clicar em Next e agora nós já podemos criar o nosso usuário. Perfeito, mas agora nós precisamos de criar a nossa Access Key, nós precisamos de ter acesso às credenciais desse usuário. Então nós vamos acessar aqui o usuário que nós acabamos de criar, nós vamos navegar até Security Credentials e nós vamos aqui criar uma Axis Key. Então vamos Create Axis Key.

**[02:17]** Temos aqui vários use cases que nós temos ou onde nós precisamos utilizar essas credenciais, eu vou escolher aqui com a Mandline Interface, ele me dá algumas alternativas aqui, porém nós vamos simplesmente confirmar que nós entendemos as recomendações acima, ele, por exemplo, recomenda aqui para nós utilizarmos o AWS Cloud Shell, então nós podemos utilizar aqui um Shell dentro do nosso próprio console, e podemos utilizar o AWS shell dentro do nosso próprio console, e podemos utilizar a WSL por aqui, ou então nós podemos trabalhar aqui com a WSL versão 2, porém através do IAM Identity Center, onde nós podemos utilizar Single Sign-On, podemos inclusive habilitar o Multifactor Authenticator, dessa forma nós trabalhamos com credenciais de curto prazo e todo dia ou a cada período específico de tempo nós precisamos de fazer um novo login tá claro que essa forma mais recomendada porém para facilitar a nossa vida nós vamos trabalhar com essas credenciais aqui de longo prazo mesmo beleza vou marcar aqui essa confirmação vou dar um next eu posso colocar aqui alguma tag mas eu vou deixar aqui essa opção em branco e vou criar a nossa access que e que eu já tenho as minhas credenciais tá a nossa axis que a nossa Secret access que beleza se nós saímos dessa página aqui nós não teremos mais acesso a nossa access que a nossa Secret aqui nós podemos baixar aqui um arquivo CSV, porém eu já vou configurar o nosso AWS CLI, tá?

**[03:46]** Para isso eu vou voltar aqui no terminal, deixa eu dar um clear, e nós executaremos o seguinte, AWS Configure. Opa, coloquei errado, né? AWS Configure com E. Deixa eu voltar aqui para ficar um pouquinho melhor, vou dar um clear, AWS, configure, beleza, e aqui nós temos agora que colocar a nossa Axis Key, então vou copiar essa Axis Key, vou voltar aqui ao terminal e pronto, agora eu vou voltar aqui de novo para copiar a nossa Secret Axis Key, perfeito, nós precisamos colocar aqui a nossa região default Eu vou colocar o s Ist2 Mas nós poderíamos colocar aqui qualquer região O default Put format, eu vou colocar como JSON E aqui beleza, nós já temos As nossas credenciais configuradas Mas como que eu sei que Agora está funcionando, que eu consigo me comunicar com a AWS Através da AWS CLI Bom, nós podemos executar aqui o comando Novamente, AWS EC2 describe VPCs.

**[04:50]** Beleza? Vamos aguardar aqui um pouquinho. E perfeito. Agora sim nós conseguimos executar o nosso comando com sucesso, tá? Bom, o que aconteceu aqui quando nós executamos a AWS Configure? Na verdade, o que aconteceu foi que foi criado aqui um arquivo específico, tá? Nós podemos navegar aqui até a nossa, a pasta do nosso usuário, o diretório do nosso usuário e nós temos ali um diretório oculto que é o .aws, pelo menos no Mac, tá? Isso vai depender do seu sistema operacional. funcional. Nós temos aqui já alguns diretórios e temos dois arquivos importantes. Nós podemos visualizar aqui o arquivo config, deixa eu dar um clear, e vamos visualizar aqui o arquivo config que foi adicionado. Então, ele colocou aqui a região o ss2 que nós especificamos e ele colocou aqui o output json. E nós podemos também dar uma olhada no arquivo credentials que tem a nossa access key ID e a nossa secret access key, exatamente conforme nós definimos.

**[05:48]** Então sempre que nós executamos o comando AWS ali, ele vai buscar essas credenciais nesses arquivos e vai utilizá-las, certo? Nós poderíamos ter mais de um profile, nós temos aqui o profile default somente, porém se nós quiséssemos acessar uma outra conta, então nós teríamos que criar um outro usuário em uma outra conta e nós poderíamos criar um outro profile para esse usuário e nesse caso nós precisaríamos especificar o profile em cada comando que nós fôssemos utilizar ou então setar uma variável de ambiente específica, a variável AWS profile, mas nós não queremos complicar as coisas, nós vamos manter aqui simplesmente com as credenciais do nosso usuário default. Então, eu vou manter simplesmente esse profile default. E é claro que terminando essa aula aqui, eu vou excluir a minha Axis Key e depois criarei uma outra Axis Key para que a gente continue aprendendo mais sobre EKS.

**[06:44]** Eu espero que você tenha gostado, vejo você na nossa próxima aula.

---

← [Instalando as Ferramentas](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a04-instalando-as-ferramentas.md) · [Criando o primeiro Cluster no EKS](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a06-criando-o-primeiro-cluster-no-eks.md) →
