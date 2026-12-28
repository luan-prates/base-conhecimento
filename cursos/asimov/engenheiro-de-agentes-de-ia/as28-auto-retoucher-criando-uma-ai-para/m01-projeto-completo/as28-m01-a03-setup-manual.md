---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Auto Retoucher - Criando uma AI para fotógrafos (projeto)"
modulo: "Projeto completo"
aula: 3
titulo: "Setup manual"
duracao: "06:20"
status: transcrita
conteudo_id: 87921
video_id: "4f6dbfd4-d2b1-45b0-a580-dbf9faec3c7d"
temas: []
---

# Setup manual

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Auto Retoucher - Criando uma AI para fotógrafos (projeto)](../as28-auto-retoucher-criando-uma-ai-para.md) › [Projeto completo](as28-m01-projeto-completo.md)

← [AI Setup](../m01-projeto-completo/as28-m01-a02-ai-setup.md) · [Como construiremos o nosso projeto](../m01-projeto-completo/as28-m01-a04-como-construiremos-o-nosso-projeto.md) →

Material: <https://drive.google.com/file/d/1Nw5y8a-OZzo1TLttWFN9RS6KBDofN1EO/view?usp=sharing>

## Transcrição

**[00:00]** Fala galera, sejam muito bem-vindos. E o nosso objetivo hoje é bem simples, eu vou guiar vocês durante o processo de setup do projeto Auto Retoucher. Tranquilo? O primeiro passo para que a gente consiga rodar o projeto é que vocês tenham feito o download, vocês vão precisar desse arquivo aqui, onde estão todos os arquivos necessários para a execução do projeto, tá certo? Obviamente nós vamos disponibilizar esse arquivo aqui para vocês, beleza? Como vocês podem ver, ele está compactado no formato zip e a gente precisa fazer a execução desse cara, beleza? A execução não, perdão, a extração. Então a gente pode fazer isso de diversas maneiras, tá? Vocês podem usar o Winrar, os que tiverem, ou se usarem o Windows 11, assim como eu, vocês podem usar a ferramenta nativa do Windows 11, que é específica para a extração. Então vocês vão clicar aqui em extrair tudo, e vão tocar aqui em procurar para selecionar a pasta onde vocês querem que esse projeto fique, beleza?

**[00:59]** Eu vou criar uma pastinha para ele, vou chamar de Retoucher Instalação Manual, beleza? E vamos fazer a extração. Vocês vão ver que é bem rapidinho, já foi, tá? Aqui na minha outra tela ele já abriu o arquivo certinho, vocês podem ver que a gente tem toda a estrutura do projeto aqui, incluindo um readme, que basicamente vai ser o guia de instalação para a gente, beleza? Eu vou seguir todos os passos dele, exatamente como ele manda, para vocês verem que vai funcionar direitinho aí na máquina de vocês também, mesmo que vocês não tenham tanto conhecimento de programação, beleza? A primeira coisa que a gente vai fazer, depois de ter extraído, é selecionar uma IDE. Aí fica ao critério de vocês. Eu, particularmente, uso o Antigravity, como eu tenho o costume de usar o Antigravity, já desde que lançou praticamente, então eu vou usar o Antigravity, mas vocês fiquem à vontade para usar o VSCode ou Custer, aí vocês façam como acharem melhor. E aqui vocês vão procurar a pasta onde vocês salvaram esse cara. O meu vai estar aqui em projetos e Retoucher Instalação Manual. Eu vou entrar aqui dentro do arquivo e tocar em Select Folder, beleza? A gente já carregou todos os arquivos do projeto, ele muito provavelmente vai pedir para eu confiar na fonte dos arquivos, talvez não, mas se eu despedir isso, vocês só confirmem, tá? Que confiam. E aqui a gente vai ter o nosso arquivinho Readme. Nele vocês vão ter um passo a passo detalhado, beleza? Vocês podem ver que o primeiro passo é instalar o gerenciador UV, que é a ferramenta mais rápida, eu acho, para gerenciamento de pacotes hoje, vocês vão entender o porquê. Se vocês não tiveram a instalação, vocês só vão copiar isso aqui e colar no terminal de vocês, no PowerShell, se tiver no Windows, tá?

**[02:41]** No Mac, no Linux, o comando muda e é esse daqui. Como eu já tenho o UV, como comentei com vocês, eu uso já tem um tempo, então eu só vou colar aqui o UVaVersion, só para confirmar. Se vocês não têm certeza, antes de baixarem, executem, porque talvez vocês já tenham instalado em algum outro projeto, beleza? Então aqui eu já confirmei que eu tenho o UV, que é o gerenciador de pacotes que nós vamos usar, e agora eu preciso as chaves de API. Por quê? Porque como esse projeto é basicamente um editor inteligente, a gente precisa ter os cérebros pensantes, que são as inteligências artificiais, e a gente só vai conseguir o acesso a elas através da API. E vocês vão ver que gerar essas chaves de API é bem simples. A gente vai tocar no linkzinho que estava disponível para o Google AI Studio, para a gente gerar a chavezinha que vai conversar com a gente, que vai ser o agente textual, de fato, tá? Vocês vão entrar nesse link, só tocar aqui, criar chave de API, depois criar chave, leva alguns segundinhos e vai estar tudo pronto. Beleza, chave de API pronta, a gente copia aqui, e vocês vão ver que indo um pouco mais para baixo, a gente tem o passo 3, que é configurar o arquivo env, que é literalmente na pasta raiz do projeto, ou seja, fora dessas pastinhas, aqui na raiz, na mesma altura desses arquivos, agente.py, api.py, enfim. Então a gente vai criar um new file, env, e beleza. Como aqui a gente já tem a estrutura certinha de como a gente deve configurar a chave, a gente só vai colar aqui e começar a substituir pelas chaves que a gente vai pegar nos sites que o guia recomenda. A primeira é a Google API Key, tá? Que é essa daqui, Ctrl-S para salvar, e agora a

**[04:23]** gente vai atrás da chave do Full AI. O Full AI, diferente do Google, a gente não tem uma versão gratuita, tá? Então vocês vão precisar adicionar alguma recarga. Salvo engano, o valor mínimo da recarga, eu acho que é 10 dólares, mas como vocês podem ver, rende bastante, porque eu já fiz muitos testes e ainda não saiu dos 9 dólares. Então a gente vai aqui em ADDK, a gente vai colocar aqui, setup manual 2, create key, minha chave foi criada, a gente só copia, volta para a pastinha env, para a chave, perdão, e cola aqui. Depois Ctrl-S e já configuramos essa parte. As credenciais já estão ok. Agora a gente vai fazer a instalação das dependências do projeto, e é por isso que o UV é tão bom, porque só com esse arquivo UVsync, se você tiver recebido dentro do projeto os arquivos py, project e o uvloc, você já vai ter todas as versões, até do Python, que o criador do projeto utilizou para rodar ele. Então você vai rodar de acordo com os testes que a gente fez aqui na Zmove, e toda a instalação apenas com um simples comando, que é o uvsync. A gente toca aqui, uvsync, enter, ele cria automaticamente um ambiente virtual e instala todas as bibliotecas que estão no py, project e que estão com as suas versões locadas aqui no uvloc. Então é muito simples de fazer. Depois disso, é só a gente executar o servidor, que é só vocês copiarem esse código aqui. Eu vou limpar aqui com CLS, só para ficar mais clean. A gente vai colar esse cara, a gente

**[06:05]** espera um pouquinho e beleza. Application startup complete. A gente toca aqui e já está pronto para que a gente analise as nossas fotos. E é isso pessoal, é um processo bem simples e eu espero que vocês tenham entendido. Até a próxima!

---

← [AI Setup](../m01-projeto-completo/as28-m01-a02-ai-setup.md) · [Como construiremos o nosso projeto](../m01-projeto-completo/as28-m01-a04-como-construiremos-o-nosso-projeto.md) →
