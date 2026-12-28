---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Jarvis - seu agente pessoal com Claude Code (projeto)"
modulo: "Projeto Completo"
aula: 4
titulo: "Gerando chaves de acesso do OpenRouter e do Fal.ai"
duracao: ""
status: material
conteudo_id: 93876
video_id: ""
temas: []
---

# Gerando chaves de acesso do OpenRouter e do Fal.ai

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Jarvis - seu agente pessoal com Claude Code (projeto)](../as04-jarvis-seu-agente-pessoal-com-claude-code.md) › [Projeto Completo](as04-m01-projeto-completo.md)

← [Configurando o NeoStitch](../m01-projeto-completo/as04-m01-a03-configurando-o-neostitch.md) · [Criando uma interface de alto nível do zero](../m01-projeto-completo/as04-m01-a05-criando-uma-interface-de-alto-nivel-do-zero.md) →

Material: <https://drive.google.com/file/d/1z02AA-KoyqPEH8FhRRCoYnh8HZwpBNWx/view?usp=sharing>

## Conteúdo

Essa aula mostra como criar as duas chaves de API que o NeoStitch usa para gerar as interfaces: a do **OpenRouter**, responsável pelas imagens e pelos vídeos, e a do **Fal.ai**, usada para transformar imagens em modelos 3D. Para cada plataforma, veremos como criar a conta, adicionar créditos e gerar a chave. No final, vamos ver quanto custa cada tipo de geração e onde colocar as chaves para que o NeoStitch passe a usá-las.

#### O que é uma chave de API

Uma **chave de API** (*API key*) é uma sequência longa de caracteres que identifica você quando um programa faz uma requisição a um serviço. Ela funciona como o cartão de acesso de um prédio: quem estiver com o cartão entra, e tudo o que essa pessoa consumir é cobrado da conta do dono.

Por isso, três cuidados valem para qualquer chave:

- **Não compartilhe:** nada de colar a chave em mensagens, prints ou repositórios públicos;
- **Limite o gasto:** sempre que a plataforma permitir, defina um teto de créditos por chave;
- **Revogue se vazar:** apague a chave comprometida no painel e crie outra. A antiga para de funcionar na hora.

#### As duas plataformas

O **OpenRouter** reúne modelos de inteligência artificial de vários fornecedores em um único lugar. Com uma só chave e um só saldo, você acessa centenas de modelos, inclusive os de geração de imagem, como o GPT Image, o Nano Banana e o Qwen Image, e alguns modelos de vídeo. É por ele que o NeoStitch gera as imagens e os vídeos das interfaces, por isso essa chave é **obrigatória**.

O **Fal.ai** segue a mesma lógica, mas é mais rico em modelos visuais: vídeo, segmentação, detecção de objetos e conversão de imagem em 3D. No NeoStitch, ele entra em um ponto específico, quando um elemento da interface, como um personagem, precisa virar um modelo 3D de verdade com o **Tripo**. Se você não pretende trabalhar com 3D, pode deixar essa chave para depois.

#### OpenRouter

##### Criando a conta

1. Acesse [openrouter.ai](https://openrouter.ai/) e clique em **Sign up** (cadastrar), no canto superior direito.
2. Entre com uma conta Google, GitHub ou com e-mail e senha.
3. Depois do login, você cai na página inicial já autenticado.

##### Adicionando créditos

O OpenRouter funciona com saldo pré-pago: você compra créditos em dólar e cada geração desconta o valor correspondente, de acordo com o preço de cada modelo (exibido na página de cada um em [openrouter.ai/models](https://openrouter.ai/models)).

1. Acesse a página de créditos em [openrouter.ai/settings/credits](https://openrouter.ai/settings/credits). No menu lateral das configurações da conta, ela aparece como **Credits** (créditos).
2. O campo **Total available** (total disponível) mostra o saldo atual da conta.
3. No quadro **Buy Credits** (comprar créditos), clique em **Add credits** (adicionar créditos), informe o valor e conclua o pagamento com cartão.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/openrouter_pagina_creditos-1024x366.png)

Ao lado, o quadro **Auto Top-Up** (recarga automática) permite cadastrar um cartão para que a conta seja recarregada sozinha quando o saldo ficar baixo. Para começar, não é necessário ativá-lo.

##### Gerando a chave

1. Acesse a página de chaves em [openrouter.ai/settings/keys](https://openrouter.ai/settings/keys). No menu lateral, ela aparece como **Keys** (chaves), dentro do grupo **Workspace** (espaço de trabalho).
2. Clique no botão **New key** (nova chave), no canto superior direito.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/openrouter_pagina_chaves-1024x299.png)

1. Na janela **Create API key** (criar chave de API), preencha os campos: 

   - **Name:** um nome que diga onde a chave será usada, como `neo-stitch`;
   - **Expiration:** por quanto tempo a chave vale, de **1 hour** (uma hora) a **1 year** (um ano), ou **No expiration** (sem expiração). Depois de escolher, a janela mostra a data exata em que a chave vai expirar;
   - **Credit limit:** o máximo de créditos que essa chave pode consumir. Há valores prontos (**$50**, **$250**, **$1,000**), a opção **Custom amount** (valor personalizado), que abre um campo para digitar o valor em dólar, e **No limit** (sem limite), que permite que a chave gaste todo o saldo da conta;
   - **Reset limit every:** opcional; faz o limite voltar a zero a cada período. Sem essa opção, a chave que atingir o limite passa a ser recusada até você aumentá-lo.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/openrouter_formulario_chave-1024x486.png)

No exemplo da imagem, a chave `exemplo` foi configurada sem expiração e sem limite de créditos. Nessa combinação, o OpenRouter exibe um aviso amarelo no fim da janela: se a chave vazar, ela pode gastar todo o saldo da conta até ser apagada. Por isso, prefira definir um limite compatível com o quanto você pretende gastar.

1. Clique em **Create** (criar), no rodapé da janela.
2. A janela **Your new key** (sua nova chave) exibe a chave, que começa com `sk-or-v1-`. Clique no botão de copiar, à direita da chave, e guarde-a em um lugar seguro: o aviso logo abaixo deixa claro que ela não será exibida de novo.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/openrouter_chave_criada-1024x487.png)

Ao fechar a janela, a chave aparece na lista da página **API keys**, com a data de expiração (**Expires**), a última vez em que foi usada (**Last Used**), quanto já gastou (**Key usage**) e o limite definido (**Key limit**).![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/openrouter_lista_chaves-1024x251.png)

> **Importante:** para apagar uma chave, clique nos três pontos no fim da linha dela e escolha **Delete** (excluir).

#### Fal.ai

##### Criando a conta

1. Acesse [fal.ai](https://fal.ai/) e clique em **Log in** (entrar), no canto superior direito.
2. Escolha entre Google, GitHub ou e-mail e senha.
3. Ao concluir, você é levado ao painel da plataforma.

##### Adicionando créditos

O saldo atual aparece o tempo todo no topo do painel, no botão **Credits**. Para recarregar:

1. Clique em **Settings** (configurações), no menu superior.
2. No menu lateral, dentro de **Usage & Billing** (uso e faturamento), clique em **Credits & Tiers** (créditos e níveis).
3. Em **Current balance** (saldo atual), clique em **Add credits** (adicionar créditos), informe o valor e conclua o pagamento.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/fal_pagina_creditos-1024x459.png)

O botão **Auto top-up**, ao lado, ativa a recarga automática quando o saldo fica baixo. Se o saldo estiver zerado, as gerações são recusadas.

##### Gerando a chave

1. No canto superior esquerdo do painel, confira se a conta selecionada é a correta. As chaves pertencem à conta selecionada (pessoal ou de um time), e não à pessoa que as criou.
2. Acesse [fal.ai/dashboard/keys](https://fal.ai/dashboard/keys) ou, em **Settings**, clique em **API Keys** (chaves de API), no grupo **Developer** (desenvolvedor) do menu lateral.
3. Clique em **Add key** (adicionar chave), no canto superior direito da lista.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/fal_pagina_chaves-1024x490.png)

1. No painel **Create API key** (criar chave de API), que abre à direita, preencha os campos: 

   - **Name:** um nome que identifique o uso, como `neo-stitch`;
   - **Expiration:** por quanto tempo a chave vale. O padrão é **No expiration** (sem expiração);
   - **Description:** opcional; uma frase sobre onde a chave será usada;
   - **Presets:** o conjunto de permissões da chave. Deixe marcado **API**, indicado como **Recommended** (recomendado), que permite executar qualquer modelo da plataforma. As outras opções, como **Deploy** (publicação de aplicações próprias), **Read-only** (somente leitura) e **Billing** (faturamento), servem a usos mais avançados.
2. Clique em **Create preset key** (criar chave com as permissões escolhidas), no canto inferior direito.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/fal_formulario_chave-1024x491.png)

1. A janela **API key created** (chave de API criada) mostra a chave, que começa com `fal_sk_`. Clique em **Copy key** (copiar chave) e só depois em **Done** (concluído).

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/11/fal_chave_criada-1024x490.png)

> **Atenção:** o Fal.ai mostra a chave completa uma única vez, como avisa o quadro **Save this key now** (salve esta chave agora). Se você fechar a janela sem copiar, não há como recuperá-la: revogue essa chave e crie uma nova. Para revogar, clique nos três pontos no fim da linha da chave e escolha **Revoke key** (revogar chave).

#### Quanto custa

Cada geração consome créditos, e o valor varia bastante conforme o tipo de mídia:

- **Imagens:** são baratas. Com os modelos usados no NeoStitch, cada imagem sai por volta de 4 a 5 centavos de dólar. Ainda assim, explorar uma interface envolve muitas rodadas de cinco imagens, e o gasto se acumula;
- **Vídeos:** são de longe a parte mais cara. Um clipe de poucos segundos pode custar alguns reais. Pedir vídeos mais curtos reduz o custo, mas eles não são obrigatórios: os modelos de imagem já entregam bons resultados;
- **Modelos 3D:** a conversão de imagem em 3D com o Tripo, no Fal.ai, custa centavos por modelo.

O próprio NeoStitch mostra uma estimativa do custo de cada pedido antes do envio.

> **Dica:** para começar gastando pouco, coloque créditos apenas no OpenRouter, algo em torno de R$ 10 a R$ 20, que já permite explorar bastante. Na página de modelos, também existem opções mais baratas ou até gratuitas; a qualidade costuma cair um pouco, mas vale testar e pedir ao Claude Code que adapte o projeto para elas.

#### Onde colocar as chaves

O NeoStitch lê as chaves de duas variáveis de ambiente:

- **`OPENROUTER_API_KEY`:** a chave do OpenRouter, que começa com `sk-or-v1-`;
- **`FAL_KEY`:** a chave do Fal.ai, que começa com `fal_sk_`.

Há três formas de cadastrá-las, e qualquer uma funciona:

1. **Pelo Claude Code:** com o projeto aberto, cole as chaves na conversa e peça para ele salvá-las no arquivo `.env` do NeoStitch.
2. **Pelo próprio app:** clique no botão **Config** do NeoStitch e cole cada chave no campo correspondente.
3. **Editando o arquivo `.env`:** abra o arquivo `.env` na pasta do projeto (crie-o, se não existir) e escreva uma chave por linha, sem aspas e sem espaços ao redor do sinal de igual:

```
OPENROUTER_API_KEY=sk-or-v1-sua-chave-aqui
FAL_KEY=fal_sk_sua-chave-aqui
```

```
OPENROUTER_API_KEY=sk-or-v1-sua-chave-aquiFAL_KEY=fal_sk_sua-chave-aqui
```

> **Cuidado:** o `.env` guarda as suas chaves em texto puro. O NeoStitch já o deixa fora do Git, mas nunca envie esse arquivo para outras pessoas nem publique prints com o conteúdo dele.

Com as duas chaves cadastradas, o NeoStitch está pronto para gerar as primeiras imagens, os vídeos e os modelos 3D das suas interfaces.

---

← [Configurando o NeoStitch](../m01-projeto-completo/as04-m01-a03-configurando-o-neostitch.md) · [Criando uma interface de alto nível do zero](../m01-projeto-completo/as04-m01-a05-criando-uma-interface-de-alto-nivel-do-zero.md) →
