---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para UX e UI"
modulo: "Módulo 01"
aula: 4
titulo: "PREPARAÇÃO E SANITIZAÇÃO DE DATASETS"
formato: video
duracao: "07:27"
status: transcrita
video_id: "6a01eaeed063f40da67b47b1"
temas: []
---

# PREPARAÇÃO E SANITIZAÇÃO DE DATASETS

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para UX e UI](../d05-ferramentas-de-ia-para-ux-e-ui.md) › [Módulo 01](d05-m01.md)

← [REFINAMENTO DE UX WRITING E COMUNICAÇÃO TÉCNICA](../m01/d05-m01-a03-refinamento-de-ux-writing-e-comunicacao-tecnica.md) · [LABORATÓRIO: STRUCTURED PROMPTS NO AI STUDIO](../m01/d05-m01-a05-laboratorio-structured-prompts-no-ai-studio.md) →

## Transcrição

**[00:08]** Olá pessoal. Bemvindo a nossa aula. Bom, até agora nós refinamos requisitos vindos dos nossos proutrowner, dos nossos stakeholders da nossa empresa. Porém, manter 1 sistema em produção é mais do que apenas escutarmos stakeholders, nós escutarmos nossos usuários através de várias ferramentas que temos hoje como o Zendesk, como os reviews das lojas no caso de 1 aplicação mobile. Então é muito importante a gente pegar esses dados e através desses dados a gente mapear melhorias ou bugs que a gente não pegou na nossa etapa de desenvolvimento porém esses recursos nessa essas fontes de dados normalmente aparecem com várias promoções como xingamentos ou informações não precisas e o pior de tudo e dados sensíveis né então não é incomum de usuários colocarem seus emails seus documentos e tudo mais nos reviews o que é 1 risco caso você pegue esse dado e queira trabalhar em cima dele então é muito importante a gente sanitizar esse dado antes da gente tratar para melhorias no nosso sistema. Então é isso que nós vamos fazer na aula de hoje. Nós vamos pegar 1 simulação de 1 set de dados de 1 loja My App Store e vamos utilizar a LM para fazer a limpeza desse dado para a gente conseguir tratar ele e dele gerar ticket gerar fazer 1 análise do que nós podemos melhorar o nosso sistema então eu já tenho aqui na minha tela 1 exemplo eu simulei 1 set de dados 1 Jason onde eu tenho aqui o identificador eu tenho o autor tão

**[01:51]** né que veio do do meu sistema pode ser portanto da App Store ou do Google ou da Google Store. E aqui nós temos o que é mais importante que é o texto, né? Então, nós temos algumas reclamações, app lixo, foi fazer 1 PIX, a tela ficou branca, tive que fechar a Evelyn de novo. Com o CPF, obviamente, CPF eu também simulei ou 1 outra mensagem até de produção ignorar então assim provavelmente veio de alguém fazendo 1 teste de produção aqui só por xingamento odeio banco de vocês gente João da agência do centro foi super grosso comigo nada a ver com o aplicativo foi 1 questão da agência e pessoa colocou aqui por exemplo 1 review de 1 bot né alto reply seu ticket foi recebido Então, lógico, esse aqui é 1 data site super pequeno, que é só pra gente demonstrar, mas é é muito importante você pegar, né, 000 dataset completo da sua fonte, o Zendeski, por exemplo, pra você tratar e e é 1 fonte muito valiosa, né de melhorias e problemas para o seu sistema que você tá cuidando porém do jeito que tá não é 1 fonte muito boa então vamos usar a nossa LM para limpar ele ok?

**[03:00]** Nós vamos aqui no nosso e a Studio, né? Novamente lembrando, você pode usar qualquer ferramenta LM que você tenha disponível. Aqui no caso eu estou usando 0EA Studio, porém funciona tanto com o ChatGPT, com cloud, de psique qualquer outra ferramenta que você tem mais importante para entender as técnicas que nós vamos aplicar aqui como nós temos na outra aula a primeira coisa o que que nós vamos fazer tanto a gente colocar aqui o nosso dataset trabalhar com ele vamos criar 1 1 System instructions para o nosso a nossa análise então vou vir aqui insistem strong shows então vim aqui e vou já copiar o o pronto eu já criei aqui mas a gente vai vai detalhar ele passo a passo bom então eu coloquei é o apresentador de dados título é para te gravar aqui é que eu vou colocar o meu System prompt Então vamos lá sempre a gente pensa assim como estruturar, né?

**[04:08]** Então primeiro, eu dou 1 papel, tá, para o meu, para o o que a minha lei lembra fazer, então eu quero que ela tu ir como 1 engenheiro de dados sênior e analista de LGPD compliance, lembra dos dados sensíveis a gente quer tirar esses dados sensíveis e não é importante para a nossa e é 1 risco é 1 risco de insegurança você trabalhar com 1 dado sensíveis sem a necessidade de precisar de dados sensíveis né Então o objetivo é sanitizar 1 dataset bruto de feedbacks de usuário, preparando para análise de produtos. E aqui eu coloco as regras de sanitização. Então, Anonimação, então eu quero que remova qualquer dado pessoal e ai ai dos campos de texto como CPF, emails, telefones ou nomes de terceiros. Substituo por essa hashtag redak, a remoção de ruídos. Então descarte completamente, não inclua pude registros que sejam mensagens automáticas de bote ticket de teste desenvolvimento ou reclamações puramente de atendimento físico pessoal sem relação com software e preservação do contexto técnico mantém intactos todos os detalhes sobre o bug modelos de aparelho fluxo navegação informações de UX e o formato esperado gera estritamente 1 Jason válido contendo apenas os tickets úteis e sanitizados o campo autor deve ser substituído por 1 1 AD Anonyizado então com isso aqui eu já estou delimitando muito bem o que a LM vai fazer com os dados que eu vou mandar pra ela. Legal?

**[05:33]** E aqui no meu pronto, que que eu vou fazer? Simplesmente eu vou colocar os meus dados, né, meu Jason. Então eu vou, ir aqui, eu colocar aqui nos dá gravar executar melhor o grau para a gente analisar melhor vou jogar ele no nosso visual no nosso visual Studio o copo as text eu vou criar aqui como 1 pai ou sanitizeed feedback. Jason eu vou colar o nosso resultado. Então o que que ele fez? Ele limpou né, aquelas que a gente não queria né, como segundo a regra, manteve o contexto então mesmo xingamento, mas o mais importante não xingamento sim, a situação né, que foi fazer 1 PIXtado ficou branco, tive que fechar e abrir de novo. E o CPF ele ele tirou essa informação sensível aqui ó 1 bug né interessante toda vez que tenta agendar por dia 31 mês que tem 30 dias web creche usa iPhone 13 e gente comprovante de transferência antigamente ficava na cara e agora tem que dar 3 cliques para a chave do telefone é que deve né então tirou essa informação então com isso né nessa aula nós utilizamos né as capacidades da LM para fazer essa limpeza.

**[06:53]** É muito importante que a LM sempre atua como 1 auxiliar, isso não tira, por exemplo, a função de 1 analista de dados para datas mais complexos e relações e datas. Aqui o que a gente quer simplesmente era limpar os dados para com ele na próxima aula, a gente trabalhar em cima desses dados para gerar novos tickets, novos requisitos para o nosso projeto. Então, assim ficar a aula de hoje e nós nos vemos na próxima aula. Tchau tchau.

---

← [REFINAMENTO DE UX WRITING E COMUNICAÇÃO TÉCNICA](../m01/d05-m01-a03-refinamento-de-ux-writing-e-comunicacao-tecnica.md) · [LABORATÓRIO: STRUCTURED PROMPTS NO AI STUDIO](../m01/d05-m01-a05-laboratorio-structured-prompts-no-ai-studio.md) →
