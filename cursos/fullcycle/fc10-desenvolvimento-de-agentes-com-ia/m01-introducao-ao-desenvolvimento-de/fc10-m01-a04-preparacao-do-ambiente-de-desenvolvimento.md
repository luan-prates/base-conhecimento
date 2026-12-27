---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Introdução ao Desenvolvimento de Agentes de IA"
aula: 4
titulo: "Preparação do Ambiente de Desenvolvimento"
duracao: "04:07"
status: transcrita
conteudo_id: 18091
video_id: "f294a0c6-02e2-4336-8670-3019be254099"
temas: []
---

# Preparação do Ambiente de Desenvolvimento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Introdução ao Desenvolvimento de Agentes de IA](fc10-m01-introducao-ao-desenvolvimento-de.md)

← [Como Aprender na Era da IA](../m01-introducao-ao-desenvolvimento-de/fc10-m01-a03-como-aprender-na-era-da-ia.md) · [O Que É Um Agente de IA](../m02-criando-primeiro-agente-de-ia/fc10-m02-a01-o-que-e-um-agente-de-ia.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre preparação do ambiente de desenvolvimento. Aqui está o que nós precisamos para acompanhar essa disciplina. Nós já dissemos que o Python será a linguagem de programação utilizada. Nós vamos utilizar a versão 3.12, que é uma versão segura, não é a última do Python, mas é uma versão segura, compatível com qualquer das bibliotecas e ambientes que nós vamos utilizar. Recomendo que você faça a instalação dele usando uma ferramenta como o MIS. Eu tenho ela na minha máquina. Ela permite que você gerencie uma ferramenta, as múltiplas versões de uma ferramenta. Então você pode gerenciar o seu Node.js, o Python, Terraform e várias outras coisas sem ter que ficar fazendo uma nova instalação global.

**[00:49]** Você pode ter múltiplas instalações, inclusive, de quaisquer ferramentas. Então você pode... fazer o comando do MIS para instalar a versão 3.12, daqui a pouco troca para uma outra versão que você queira. Nós vamos utilizar o virtualenv, que vai ser o ambiente local para que ele desgrude do Python, mesmo com o MIS vai ter o Python que vai ficar global na máquina. O virtualenv vai permitir que eu crie uma cópia desse Python localmente e consiga instalar as bibliotecas tudo no projeto sem atrapalhar o restante da máquina. que é uma das ferramentas principais quando nós estamos utilizando um novo projeto Python. Então nós vamos utilizar, na verdade, nós vamos inicializar o projeto, fazer as configurações, deixar tudo pronto para que nós possamos fazer o desenvolvimento.

**[01:41]** E também utilizaremos Docker em um momento do curso, porque nós vamos ter banco de dados e outras ferramentas externas, então isso fica fácil para rodar na máquina, não é necessário instalar nada além. Então aqui eu já coloco... um asterisco em relação ao Windows, não use o Windows para você poder desenvolver, você precisa ter contato com o ambiente Unix. Utilize o WSL, nós temos o melhor tutorial feito pela FullCycle da internet que mostra como você faz a configuração do WSL2 com o Docker, a forma como você vai fazer a instalação desse Docker, fazer com que esse WSL2 seja rápido, enfim, é um material riquíssimo. E deixo aqui como referência. Mas, de modo geral, para qualquer sistema operacional, a recomendação é que você instale o Docker Desktop.

**[02:33]** É a opção visual para que você possa manipular o seu Docker. Se você não puder instalar o Docker Desktop, instale o Docker Engine, que é o Docker nativo. Faça a adaptação. Mas, independente, para qualquer sistema operacional, nós temos suporte para Docker. Em questão de IDE, eu vou utilizar o VS Code, mas tanto faz, porque nós temos um suporte muito bom de Python. Que são extensões feitas pela Microsoft. A Microsoft já investe nessa extensão faz muito tempo, mesmo antes dessa IA ser o que é. Então, você acaba se beneficiando em qualquer IDE derivada do VS Code, como o Cursor, como o Anti-Gravity.

**[03:19]** Basta instalar essas extensões Python e você já vai ter um bom suporte. Nós vamos dar muita atenção a digitar código, a autocomplete, a passar o mouse e ver as opções, ver a documentação. Então, esse ambiente aqui é um ambiente voltado principalmente para o nosso aprendizado. Todos esses pontos são valiosos. E aí nós vamos instalar o Google SDK. Nós vamos instalar a biblioteca, fazer algumas configurações, entender como que tudo funciona. Em um outro determinado momento do curso, nós vamos partir de exemplos para outras tecnologias, mas o SDK vai ser a tecnologia principal. Então, já se organize e prepare esse ambiente para que nós possamos meter a mão na massa.

---

← [Como Aprender na Era da IA](../m01-introducao-ao-desenvolvimento-de/fc10-m01-a03-como-aprender-na-era-da-ia.md) · [O Que É Um Agente de IA](../m02-criando-primeiro-agente-de-ia/fc10-m02-a01-o-que-e-um-agente-de-ia.md) →
