---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Masterclass Criando Interfaces Absurdas com IA"
modulo: "Curso Completo"
aula: 3
titulo: "Gerando a Chave de Acesso do OpenRouter"
duracao: ""
status: material
conteudo_id: 97379
video_id: ""
temas: []
---

# Gerando a Chave de Acesso do OpenRouter

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Masterclass Criando Interfaces Absurdas com IA](../as15-masterclass-criando-interfaces-absurdas-com.md) › [Curso Completo](as15-m01-curso-completo.md)

← [Guia de Instalação – Claude Code](../m01-curso-completo/as15-m01-a02-guia-de-instalacao-claude-code.md)

## Conteúdo

Essa aula mostra como criar as duas chaves de API que o NeoStitch usa para gerar as interfaces: a do OpenRouter, responsável pelas imagens e pelos vídeos, e a do Fal.ai, usada para transformar imagens em modelos 3D. Para cada plataforma, veremos como criar a conta, adicionar créditos e gerar a chave. No final, vamos ver quanto custa cada tipo de geração e onde colocar as chaves para que o NeoStitch passe a usá-las.

#### O que é uma chave de API

Uma **chave de API** (*API key*) é uma sequência longa de caracteres que identifica você quando um programa faz uma requisição a um serviço. Ela funciona como o cartão de acesso de um prédio: quem estiver com o cartão entra, e tudo o que essa pessoa consumir é cobrado da conta do dono.

Por isso, três cuidados valem para qualquer chave:

- **Não compartilhe:** nada de colar a chave em mensagens, prints ou repositórios públicos;
- **Limite o gasto:** sempre que a plataforma permitir, defina um teto de créditos por chave;
- **Revogue se vazar:** apague a chave comprometida no painel e crie outra. A antiga para de funcionar na hora.

#### OpenRouter

O OpenRouter reúne modelos de inteligência artificial de vários fornecedores em um único lugar. Com uma só chave e um só saldo, você acessa centenas de modelos, inclusive os de geração de imagem, como o GPT Image, o Nano Banana e o Qwen Image, e alguns modelos de vídeo. É por ele que o NeoStitch gera as imagens e os vídeos das interfaces, por isso essa chave é obrigatória.

##### Criando a conta

1. Acesse [openrouter.ai](https://openrouter.ai/) e clique em **Sign up** (cadastrar), no canto superior direito.
2. Entre com uma conta Google, GitHub ou com e-mail e senha.
3. Depois do login, você cai na página inicial já autenticado.

##### Adicionando créditos

O OpenRouter funciona com saldo pré-pago: você compra créditos em dólar e cada geração desconta o valor correspondente, de acordo com o preço de cada modelo (exibido na página de cada um em [openrouter.ai/models](https://openrouter.ai/models)).

1. Acesse a página de créditos em [openrouter.ai/settings/credits](https://openrouter.ai/settings/credits). No menu lateral das configurações da conta, ela aparece como **Credits** (créditos).
2. O campo **Total available** (total disponível) mostra o saldo atual da conta.
3. No quadro **Buy Credits** (comprar créditos), clique em **Add credits** (adicionar créditos), informe o valor e conclua o pagamento com cartão.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/image-3-1024x366.png)

Ao lado, o quadro **Auto Top-Up** (recarga automática) permite cadastrar um cartão para que a conta seja recarregada sozinha quando o saldo ficar baixo. Para começar, não é necessário ativá-lo.

##### Gerando a chave

1. Acesse a página de chaves em [openrouter.ai/settings/keys](https://openrouter.ai/settings/keys). No menu lateral, ela aparece como **Keys** (chaves), dentro do grupo **Workspace** (espaço de trabalho).
2. Clique no botão **New key** (nova chave), no canto superior direito.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/image-4-1024x299.png)

1. Na janela **Create API key** (criar chave de API), preencha os campos: 

   - **Name:** um nome que diga onde a chave será usada, como `neo-stitch`;
   - **Expiration:** por quanto tempo a chave vale, de **1 hour** (uma hora) a **1 year** (um ano), ou **No expiration** (sem expiração). Depois de escolher, a janela mostra a data exata em que a chave vai expirar;
   - **Credit limit:** o máximo de créditos que essa chave pode consumir. Há valores prontos (**$50**, **$250**, **$1,000**), a opção **Custom amount** (valor personalizado), que abre um campo para digitar o valor em dólar, e **No limit** (sem limite), que permite que a chave gaste todo o saldo da conta;
   - **Reset limit every:** opcional; faz o limite voltar a zero a cada período. Sem essa opção, a chave que atingir o limite passa a ser recusada até você aumentá-lo.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/image-5-1024x486.png)

No exemplo da imagem, a chave `exemplo` foi configurada sem expiração e sem limite de créditos. Nessa combinação, o OpenRouter exibe um aviso amarelo no fim da janela: se a chave vazar, ela pode gastar todo o saldo da conta até ser apagada. Por isso, prefira definir um limite compatível com o quanto você pretende gastar.

1. Clique em **Create** (criar), no rodapé da janela.
2. A janela **Your new key** (sua nova chave) exibe a chave, que começa com `sk-or-v1-`. Clique no botão de copiar, à direita da chave, e guarde-a em um lugar seguro: o aviso logo abaixo deixa claro que ela não será exibida de novo.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/image-6-1024x487.png)

Ao fechar a janela, a chave aparece na lista da página **API keys**, com a data de expiração (**Expires**), a última vez em que foi usada (**Last Used**), quanto já gastou (**Key usage**) e o limite definido (**Key limit**).![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/image-7-1024x251.png)

> **Importante:** para apagar uma chave, clique nos três pontos no fim da linha dela e escolha **Delete** (excluir).

#### Quanto custa

Cada geração consome créditos, e o valor varia bastante conforme o tipo de mídia:

- **Imagens:** são baratas. Com os modelos usados no NeoStitch, cada imagem sai por volta de 4 a 5 centavos de dólar. Ainda assim, explorar uma interface envolve muitas rodadas de cinco imagens, e o gasto se acumula;
- **Vídeos:** são de longe a parte mais cara. Um clipe de poucos segundos pode custar alguns reais. Pedir vídeos mais curtos reduz o custo, mas eles não são obrigatórios: os modelos de imagem já entregam bons resultados;

O próprio NeoStitch mostra uma estimativa do custo de cada pedido antes do envio.

> **Dica:** para começar gastando pouco, coloque créditos apenas no OpenRouter, algo em torno de R$ 10 a R$ 20, que já permite explorar bastante. Na página de modelos, também existem opções mais baratas ou até gratuitas; a qualidade costuma cair um pouco, mas vale testar e pedir ao Claude Code que adapte o projeto para elas.

#### Onde colocar a chave

O NeoStitch lê a chave da variável de ambiente `OPENROUTER_API_KEY`, que é a chave do OpenRouter e começa com `sk-or-v1-`.

Há três formas de cadastrá-la, e qualquer uma funciona:

1. Pelo Claude Code: com o projeto aberto, cole a chave na conversa e peça para ele salvá-la no arquivo `.env` do NeoStitch.
2. Pelo próprio app: clique no botão Config do NeoStitch e cole a chave no campo correspondente.
3. Editando o arquivo `.env`: abra o arquivo `.env` na pasta do projeto (crie-o, se não existir) e escreva a chave em uma linha, sem aspas e sem espaços ao redor do sinal de igual:

```
OPENROUTER_API_KEY=sk-or-v1-sua-chave-aqui
```

```
OPENROUTER_API_KEY=sk-or-v1-sua-chave-aqui
```

> Cuidado: o `.env` guarda a sua chave em texto puro. O NeoStitch já o deixa fora do Git, mas nunca envie esse arquivo para outras pessoas nem publique prints com o conteúdo dele.

Com a chave cadastrada, o NeoStitch está pronto para gerar as primeiras imagens e vídeos das suas interfaces.

---

← [Guia de Instalação – Claude Code](../m01-curso-completo/as15-m01-a02-guia-de-instalacao-claude-code.md)
