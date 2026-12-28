---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 4
titulo: "Iniciando o repositório de gênero"
duracao: "05:25"
status: transcrita
conteudo_id: 8023
video_id: "700cf22a-5998-4e89-8a95-6dc58e80b581"
temas: []
---

# Iniciando o repositório de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Implementar transaction](../m12-infrastructure-genres/f338-m12-a03-implementar-transaction.md) · [Testando e persistindo o gênero](../m12-infrastructure-genres/f338-m12-a05-testando-e-persistindo-o-genero.md) →

## Transcrição

**[00:00]** Então, vamos agora criar o nosso repositório, que é o repositório que vai gerenciar a parte de persistência de general. Então, para isso, eu vou começar primeiramente com o teste, porque agora tem vários testes importantes que a gente vai fazer, por exemplo, o teste para, se eu tentei inserir um general e tem as categorias, se eu passei categorias invasas, geral exception, então tem vários pequenos detalhes que a gente tem que testar, inclusive, por exemplo, inserir o general, categorias erradas. O que vai acontecer? O que vai gerar um exception? O que vai acontecer? O que acontece no final das contas? Tudo a gente tem que validar. Então, o que é que nós vamos fazer para testar aqui? Vamos aqui dentro de teste, vamos criar o nosso Clash Test, vou criá-lo manualmente mesmo, então dentro de testes, feature, vamos aqui dentro de app, repositor, temos aqui o nosso, dentro de eloquent, categoria eloquent repositor, então vamos criar aqui o nosso arquivo, que é o nosso vídeo, eloquent repositor, eu vou copiar aqui da categoria só a estrutura, ou seja, só o namespace para adiantar para a gente, nós temos ele aqui, eu posso traduzir exatamente como a gente fez aqui, no será, a gente aqui injeta o repositor, caso a gente injeta aqui, o genre, genre eloquent repositor, já no construtor, genre eloquent repositor, e o nosso model aqui, ele nada mais é do que o nosso genre, ou seja, o model genre,

**[01:44]** vou importar ele aqui, e aqui está dando erro, porque eu não coloquei essa classe com sufixo de teste, coloco aqui, teste, coloco o nome do arquivo, é o nome da classe, tem que estender, teste case, perfeito, observa onde ele estendeu esse teste case, aí está dando erro aqui ainda, porque a gente não tem implementação, o que a gente vai fazer agora? Criar aqui a nossa implementação, o nosso genre eloquent repositor, que vai recebendo no construtor o model, o nosso teste já está pré encaminhado, se eu rodar vai falhar obviamente, aqui tem que falhar mesmo, no end app, repositor, cliente, aqui nós vamos criar a nossa categoria eloquent repositor, genre eloquent repositor, eu pego a estrutura deste, digo namespace, etc, vou pegar apenas o namespace, o nome da classe, genre eloquent repositor, esse cara aqui, ele precisa, deve implementar o repositor, que é o repositor interface, uma vez que ele implementou esse cara aqui, esse contrato, ele precisa ter todos esses métodos aqui, para as operações, para dizer que dizem exatamente como o agregado de genre comporta, ou seja, determina as ações do nosso agregado de genre.

**[03:22]** Vamos colocar o nosso genre aqui, que é a nossa entidade, posso até chamar aqui de as entity, se tiver genre assim, vou colocar entity, ok, no construtor, a primeira coisa que eu tenho que fazer aqui, para passar pela primeira etapa do nosso teste, eu tenho que me injetar no construtor o módulo, a gente pega o nosso módulo, o nosso gem, coloca o número de primórdio, e está encaminhando, veja que não tem nenhum erro, está tudo certo, a gente já tem inserido a nossa variável no atributo repositor, a gente pode testar as ações, e aqui está dando erro simplesmente por conta dos retornos, deixa eu cortar aqui o nosso paginate interface, já não está dando erro mais, porque ele está pré-implementado,

**[05:08]** está faltando os retornos e tudo mais, mas de forma geral está ok, eu rodo aqui no Ctrl Alt F, não deu nenhuma falha, mas só tem um warner aqui porque a gente não tem nenhum teste, mas também não tem nenhum erro, isso é um ponto extremamente importante, então a gente criou o teste, fez passar pelo teste, e a gente pode continuar na próxima aula.

---

← [Implementar transaction](../m12-infrastructure-genres/f338-m12-a03-implementar-transaction.md) · [Testando e persistindo o gênero](../m12-infrastructure-genres/f338-m12-a05-testando-e-persistindo-o-genero.md) →
