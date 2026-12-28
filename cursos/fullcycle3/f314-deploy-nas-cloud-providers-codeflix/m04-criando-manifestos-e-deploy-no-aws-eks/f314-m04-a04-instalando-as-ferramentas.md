---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 4
titulo: "Instalando as Ferramentas"
duracao: "04:41"
status: transcrita
conteudo_id: 14960
video_id: "ae6a221d-3162-4d8d-9649-e309f5da5277"
temas: []
---

# Instalando as Ferramentas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Custos do EKS](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a03-custos-do-eks.md) · [Configurando credenciais](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a05-configurando-credenciais.md) →

## Transcrição

**[00:00]** Bom pessoal, existem diversas formas de nós criarmos e gerenciarmos um cluster no AKS. Nós podemos, por exemplo, acessar o console da AWS e a partir da sua interface gráfica nós conseguimos criar esse cluster e conseguimos gerenciar. Então, várias operações que nós temos disponíveis ali para nós gerenciarmos o nosso cluster, nós conseguimos fazer através do console. Mas nós podemos também utilizar ferramentas de infraestrutura como código, como por exemplo o AWS CLI, que utiliza código imperativo para criar, para provisionar, para gerenciar os recursos lá na AWS. Uma outra opção são ferramentas que utilizam código declarativo, como é o caso do CloudFormation ou do Terraform. Porém existe uma última opção que eu acho muito interessante, principalmente quando nós estamos trabalhando com o EKS pela primeira vez, tá? Pra nós conhecermos esse serviço e até pra nós gerenciarmos em alguns cenários mais específicos e esporádicos que é o EKS CTL que é um command line interface desenvolvido exclusivamente pra facilitar o gerenciamento do EKS, tá? Então eu vou mostrar aqui para vocês a documentação da AWS.

**[01:06]** Eu estou aqui com docs.aws.amazon.com, onde nós temos aqui uma página para configuração de utilização do Amazon EKS. Primeiro, nós precisamos de configurar o AWS CLI. Bom, para nós utilizarmos o EKS CLI, nós precisamos do AWS CLI? Sim, nós precisamos, porque nós precisamos das credenciais e nós conseguimos configurar as nossas credenciais a partir da WS-CLI. Uma vez que essas credenciais estejam configuradas, aí sim nós podemos utilizar o EKS CTL, pois ele vai utilizar as credenciais configuradas para a WS-CLI, tá? E não tem segredo, nós podemos navegar aqui até a documentação, configurar o AWS CLI, vamos abrir aqui essa página e nós temos aqui toda a parte de configuração, mas antes de configurar, nós precisamos de instalar, então nós temos aqui as instruções para instalação e atualização para a última versão do AWS CLI e isso é claro que vai depender do seu sistema operacional, eu por exemplo estou utilizando o Mac, e aqui eu tenho várias opções, eu posso instalar pela interface gráfica, ou então eu posso instalar também pelo command line, e aqui eu tenho todo o script que eu preciso executar, para instalar essa ferramenta, então se eu der uma olhada aqui, eu já estou com o AWS CL instalado, eu posso, por exemplo, rodar aqui AWS-version e aqui eu tenho a versão do AWS CL instalado, tá?

**[02:33]** Bom, eu não vou executar esse espaço aqui porque já está instalado na minha máquina e aqui tem todo o script, toda a documentação específica para você conseguir instalar essa ferramenta, tá? De acordo com o seu sistema operacional. Beleza, então nós já temos aqui a primeira ferramenta, que é o AWS CLI. Vamos voltar aqui, na próxima aula falaremos sobre a configuração, sobre credenciais de acesso, mas agora nós vamos passar aqui para a segunda parte, que é configurar o CubeCTL e o EKSCTL. Provavelmente você já tem na sua máquina o CubeCTL, porque você fez ali o módulo de Kubernetes com o Wesley, mas você pode conferir aqui tudo e você pode instalar caso você não tenha ou você pode atualizar então tem aqui um link instalar ou atualizar o Cube CTL e ele mostra aqui na própria documentação da AWS os passos que você precisa executar, tá bom? Então nós podemos aqui verificar qual é a versão utilizada aqui na minha máquina porque eu já instalei o que você PL beleza estou trabalhando aqui com a versão 1.29.1 e eu posso atualizar agora para versão 30 beleza agora nós vamos voltar aqui porque nós precisamos de instalar por fim o EKS CTL, tá? Então nós temos aqui a parte de configuração, de instalação, e aqui nós temos a documentação específica do EKS, onde ele já nos direciona para a instalação, e nós vamos ter aqui também scripts, tá?

**[03:55]** Basta nós copiarmos aqui esse script e nós executarmos, caso a gente esteja trabalhando com Unix, caso a gente esteja trabalhando com Windows, nós precisamos executar esse outro script PowerShell aqui beleza então essas aqui são as três ferramentas que nós precisamos ter instaladas na nossa máquina para que a gente consiga trabalhar com elas eu não mostrei né a a versão aqui do do e caia ctl que eu estou utilizando então então vamos rodar aqui a EKS CPL version, e eu estou utilizando a versão 0.188.0 0.188.0 e dessa forma a partir da próxima aula nós podemos configurar as nossas credenciais então finalmente criar o nosso primeiro cluster, eu espero que você tenha gostado vejo você na nossa próxima aula

---

← [Custos do EKS](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a03-custos-do-eks.md) · [Configurando credenciais](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a05-configurando-credenciais.md) →
