---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 10
titulo: "Exemplo com PR e outras considerações"
duracao: "03:16"
status: transcrita
conteudo_id: 16724
video_id: "a0ec00e2-ad2d-4818-8b6b-7e594d8f3ebb"
temas: []
---

# Exemplo com PR e outras considerações

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Exemplo prático com Agent Code Reviewer](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a09-exemplo-pratico-com-agent-code-reviewer.md) · [Soluções de terceiros para gestão](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a11-solucoes-de-terceiros-para-gestao.md) →

## Resumo da plataforma

### ID único como requisito operacional
Um prompt de aplicação precisa ter um ID único para poder ser localizado de forma previsível em qualquer ponto do sistema. Esse identificador é a âncora entre o código, o registry, a estrutura de pastas e, futuramente, mecanismos remotos de publicação ou busca. Sem essa referência estável, o projeto passa a depender de convenções implícitas, o que aumenta ambiguidade e dificulta manutenção. Quando o acervo cresce, a ausência de IDs claros rapidamente vira perda de controle operacional.

### Generalização do padrão para outro agente
Retomando o padrão já usado no Code Reviewer, o fluxo permanece o mesmo no agente de pull request: o código monta uma request, localiza o prompt pelo identificador, carrega o arquivo correspondente e envia o resultado para a LLM. O ponto novo não está no mecanismo de execução, mas no fato de que ele se aplica a outro agente sem exigir mudança estrutural no pipeline. Isso mostra que o prompt não deve ser tratado como um texto solto, e sim como um artefato endereçável dentro da aplicação.

### Exemplo do agente de pull request
No exemplo de pull request, a request contém dados simulados como informações da mudança e nomes de arquivos, que servem de entrada para o prompt. A implementação então obtém o caminho do prompt, faz o carregamento e repassa o template resolvido para a LLM, preservando o mesmo padrão de integração já estabelecido. O valor desse exemplo está em mostrar que trocar o agente não exige reinventar a infraestrutura; basta apontar para outro prompt identificado corretamente. A variação está no conteúdo e no contrato de entrada, não na disciplina de execução.

### Seleção de prompt por variável de ambiente
O ID do prompt pode ser parametrizado por variável de ambiente quando a aplicação precisa trocar o artefato ativo sem alterar código-fonte. Isso é útil para alternar entre ambientes, experimentar versões ou direcionar execuções diferentes conforme configuração operacional. Essa flexibilidade só funciona bem quando o identificador já foi definido de forma consistente, porque a variável não substitui governança; ela apenas muda qual prompt será selecionado. Em outras palavras, a configuração externa depende de uma base interna organizada.

### Seleção futura por versão
Além do ID, a seleção por versão permite escolher qual variante do prompt deve ser carregada em runtime. A ideia de versionamento já foi estabelecida anteriormente; aqui, o avanço é perceber que ID e versão formam juntos a chave prática de localização do artefato correto. Isso prepara o sistema para rollback, evolução controlada e coexistência de variantes sem colisão. Sem um identificador estável, a própria noção de versão perde utilidade operacional.

### Integração com LLM
Depois que o prompt é localizado e carregado, ele segue para a LLM pelo mesmo mecanismo de execução já conhecido. A integração continua separando três responsabilidades: identificar qual prompt usar, montar o conteúdo com as entradas da request e enviar o resultado ao modelo. Essa separação evita acoplamento entre lógica de negócio e texto do prompt, além de permitir trocar o agente ou o modelo com menos impacto. O resultado é um pipeline reutilizável para múltiplos casos de uso baseados em prompts.

### Organização consistente do projeto
A organização dos prompts precisa ser clara o suficiente para que qualquer componente consiga descobrir qual artefato carregar sem heurísticas frágeis. Registry, estrutura de pastas e convenções de nomenclatura já resolvem parte desse problema; o ponto enfatizado aqui é que tudo isso depende de identificação consistente. Quando cada prompt tem um nome estável e único, o sistema consegue crescer sem transformar localização e manutenção em trabalho manual. Escalar prompts em aplicação exige disciplina de catálogo, não apenas bons textos de instrução.

## Transcrição

**[00:01]** Bom, pessoal, e da mesma forma que a gente tem esse exemplo do CodeReviewer aqui, desse nosso agente, se você perceber, ficou tudo muito limpo para eu conseguir trabalhar na hora que eu vou desenvolver. Eu tenho um outro exemplo que faz basicamente a mesma coisa, mas aqui é no caso do pull request. Então, basicamente, eu tenho aqui um modelo, Aqui eu tenho o meu pull request, porque é um pull request, a request dele, onde eu tenho as informações, o nome dos arquivos, basicamente é uma simulação. E aqui, o que eu vou fazer no final das contas também? Eu pego o caminho do meu prompt, download para ele, na realidade isso aqui poderia ser prompt, para deixar certinho, só para seguir o mesmo padrão.

**[00:58]** onde eu tenho o meu prompt path e aqui eu acabo também mandando pra minha LLM. Então, se você perceber, pessoal, uma coisa que é claro e que tem que ficar bem transparente aí pra você. Independente de como você vai gerenciar os seus prompts, você vai perceber que o seu prompt precisa, obrigatoriamente, ter um ID. Esse seu prompt tem que ter um ID único, de alguma forma, para você conseguir carregá-lo em qualquer local do seu sistema. Independente se ele esteja em um banco de dados, independente se ele esteja na nuvem, a gente vai mostrar, daqui a pouco, a trabalhar com o Langsmith e como que isso funciona. E aí, nesse caso, a gente não está falando de registro local, mas você vai perceber que não tem como fugir. Se você não tiver uma forma extremamente clara de definir como é o seu prompt, se você não tiver uma forma bem clara de como você organiza dentro do seu projeto, tudo vai virar uma bagunça e você vai começar a perder o controle. Outra coisa também que é possível de você fazer, muitas vezes, é esse ID que você quer mudar, Você pode transformar isso em algum tipo de variável de ambiente ou qualquer coisa desse tipo. Mas, de forma geral, é importante que o seu prompt tenha um ID. E você vai ver também, nos próximos vídeos que a gente vai falar, a gente consegue também carregar esse prompt baseado na versão. Então, é super importante que você tenha essa clareza. Vamos tentar rodar esse cara aqui.

**[02:37]** é o agent pull request agora, se eu não me engano. Então, ele vai rodar, vai pegar essas informações, vai carregar ali, obviamente, na nossa pasta de prompts, e executou aqui para a gente, fez a nossa pull request bonitinha do que a gente estava imaginando. Beleza? Então, está feito e mostrado isso aqui. Agora, no próximo vídeo, a gente vai falar de um outro camarada que é uma outra forma de você fazer gestão de prompt e que é diferente dessa, mas a linha de raciocínio é muito parecida. Beleza? Então, vamos nessa!

---

← [Exemplo prático com Agent Code Reviewer](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a09-exemplo-pratico-com-agent-code-reviewer.md) · [Soluções de terceiros para gestão](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a11-solucoes-de-terceiros-para-gestao.md) →
