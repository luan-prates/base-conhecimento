---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Conceitos básicos"
aula: 6
titulo: "Internacionalização e tradução do admin"
duracao: "08:10"
status: transcrita
conteudo_id: 10871
video_id: "9f510a05-6785-411c-8f31-f0a659014ec5"
temas: []
---

# Internacionalização e tradução do admin

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Conceitos básicos](f328-m03-conceitos-basicos.md)

← [Roles e grupos](../m03-conceitos-basicos/f328-m03-a05-roles-e-grupos.md) · [Clients](../m03-conceitos-basicos/f328-m03-a07-clients.md) →

## Transcrição

**[00:00]** Saudações, beleza? Continuando nossa saga aqui no KeyCloak, nós vamos falar agora sobre intercionalização, palavra difícil de ser pronunciada, ou simplesmente tradução aqui do nosso painel administrativo ou das coisas do KeyCloak. O KeyCloak já tem um suporte bem legal a vários idiomas, tá? E essa tradução é feita via Realm. Então, eu posso ter uma situação que, num Realm, eu habilite inglês e português para os usuários e posso colocar uma linguagem padrão. O usuário pode mudar essa linguagem lá aqui na conta, no painel da conta dele. Num outro Realm, eu posso ter japonês e alemão, ou francês, por exemplo.

**[00:56]** Então, os Realms podem determinar a sua língua e isso muda completamente a forma de trabalhar. Isso é bem legal, porque eu posso colocar o KeyCloak em qualquer lugar do planeta, para qualquer tipo de pessoa utilizar. Obviamente, o padrão é inglês, como vocês já perceberam, mas como que a gente passa a mudar aqui o idioma? Então, aqui na parte de localization, nós vamos habilitar, porque ela é desabilitada por padrão. Então, aqui nós vamos habilitando todos os idiomas suportados, tá? Não significa que vai ser aquele idioma ali. É uma lista que vai permitir que a gente consiga tanto selecionar aqui, ou o usuário selecionar o idioma que ele mais prefere. Então, eu posso colocar aqui também o português, do Brasil. E aqui eu posso selecionar o português também, mas vamos salvar aqui, só para não perder essa informação. Então, vamos deixar aqui como... não, vamos colocar como português aqui, como default. Então, agora é todo mundo que logar aqui nesse Realm e o padrão vai ser português. Mas, por padrão, ele não vai já traduzir. Você vai ter que recarregar, fazer o login novamente, tá? Então, vamos chegar aqui. Inclusive, eu mexi nesse Realm, né? Então, será que se atualizar aqui, acho que ele já recarrega? Não, não recarrega.

**[02:31]** Eu tenho que fazer, porque esse era o comportamento padrão. Então, vamos sair daqui. Aqui já está traduzido. Então, olha lá, o user novo-realm.com e a senha. A gente vai ver o admin, ou pelo menos o admin deveria estar totalmente... tem algumas coisas que ainda podem não estar traduzidas, mas esses labels aqui, alguns deles não estão. Mas, de forma geral, fica bem mais fácil para quem não tem experiência com o próprio inglês. Acessar aqui eu tenho atributos e tudo mais. Inclusive, você consegue até contribuir lá com o repositório do Kiklow, que adiciona arquivos de tradução, inclusive. Ou até reportar um bug. Mas, vamos imaginar que o Zezinho, ele não queira ver o painel aqui dessa forma. Então, eu consigo chegar aqui na administração da minha conta. Na hora que eu vou personalizar, eu seleciono a minha língua, que é inglês. Pronto. Agora, voltando lá para o painel, a gente vai ver que tudo está em inglês novamente. Aqui não precisa recarregar. Então, é possível fazer isso aqui. Além disso, lá naquela área do login e nas páginas aqui que são públicas, que eu tenho a página recuperação de senha, Skify, minha senha, tem um monte

**[04:15]** de páginas que são mostradas aqui. Posso também mudar o idioma. Então, já é uma aplicação que eu posso rodar em qualquer país do mundo. Então, você configura isso da maneira que você quiser e etc. Não precisa ter nenhuma dor de cabeça. Mas, nós temos uma outra funcionalidade em relação a essa questão de tradução. Talvez você se perguntou, vamos pegar aqui o caso desses clientes. Você deve ter visto durante as aulas, em vários momentos, esse cifrão com uma palavra envolvida por chave. O que significa isso? Isso é justamente para que o Qcloak consiga chegar ali e inserir o valor correspondente à tradução que tem que ser.

**[05:13]** Vamos pegar aqui o caso, por exemplo, desse Security Admin Console. A gente quer mostrar esse cara. Mas, as pessoas que consumirem, inclusive, a API, vamos pegar o caso da API do próprio Qcloak. Você puxou alguma informação do cliente. Então, o Qcloak preenche aqui com uma informação. Ele tem um arquivo chave valor, na verdade, vários arquivos segmentados pelo sistema. A gente consegue colocar assim, aqui, equivale à tradução em português.

**[06:03]** Eu tenho aqui, equivale ao valor. Esse trecho, esse token, essa aqui, equivale à administração do Qcloak. Então, toda vez que for usado isso aqui com o idioma português, vai para isso. Eu posso criar também algo para outras linguagens. Mas, o Qcloak já tem isso aqui definido por padrão. Mas, eu posso também criar os meus. Então, eu chego lá no meu Helm, aqui em Localization, está vendo aqui embaixo? Aqui, a gente cria os nossos arquivos de tradução, porém, cadastrado no próprio Admin, que é bem mais conveniente. Então, vamos supor que eu tenha até outras questões que eu quero habilitar, eu quero cadastrar aqui no Qcloak. E eu quero que isso seja multilinguagem. Então, eu chego aqui e vou adicionar uma chave, por exemplo, XPTO.

**[07:07]** E coloco aqui a tradução disso. E salvei. Então, isso aqui está para o inglês. Português, eu faço a mesma coisa. Na verdade, aqui deveria ser tradução, né? Mas, enfim. Então, agora, na hora de definir um valor em algum lugar que eu queira que seja traduzido, eu utilizo aquela notação XPTO. Olha que interessante isso, né? Você não tem que gerar nenhum arquivo de tradução, de compilação. Quanto menos a gente programar com o Qcloak, acaba sendo melhor. Então, isso aqui vem em todo o realme. Lá no master, também, a gente tem a mesma coisa. Ah, na verdade, esse usuário aqui não tem permissão no master, né? Claro. A gente vai ter a mesma coisa, mas também não vem nada. Inclusive, aqui eu não habilitei tradução em uma outra linguagem para que a gente possa trabalhar. Show de bola, pessoal. Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Roles e grupos](../m03-conceitos-basicos/f328-m03-a05-roles-e-grupos.md) · [Clients](../m03-conceitos-basicos/f328-m03-a07-clients.md) →
