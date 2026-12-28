---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 15
titulo: "Go Template Parte 2"
duracao: "06:33"
status: transcrita
conteudo_id: 19110
video_id: "c27ab396-864b-49ed-9402-190fb9f5a390"
temas: []
---

# Go Template Parte 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Go Template Parte 1](../m01-helm-na-pratica/f424-m01-a14-go-template-parte-1.md) · [Go Template Parte 3](../m01-helm-na-pratica/f424-m01-a16-go-template-parte-3.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Bem-vindo de volta à aula. Hoje a gente vai estar aprendendo um pouquinho mais sobre Go Templates e para essa aula eu preparei aqui um assunto muito importante que é o Google em Funções. Então, antes da gente avançar, vamos dar um pouquinho de contexto aqui para o que a gente acaba utilizando esse ponto. À medida que a gente vai avançar no curso, a gente vai estar olhando novas funcionalidades do Go, do Go Template. E o significado desse ponto, ele vai mudar de certa forma, né? Por enquanto, ali, a gente não tem nenhum loop ou condicional ao redor dele. O ponto, ele vai se referenciar ao contexto atual, né? O que é o Mislotris de nível superior fornecido pelo Helm. Então, esse objeto, ele vai conter três chaves principais, que são os Valores, a Release e o Chart.

**[00:55]** Então, como a gente observa aqui, que a gente construiu aqui o nosso arquivo sandbox, a gente sabe que o contexto atual aqui desse objeto é o .Values. Por quê? A gente definiu aqui o test, onde a gente está pegando, e ele tem, meu Deus, ele tem o re-inde e o chart. Qual que é a diferença entre os dois? E por que não tem aqui um release ainda? Esse aqui ele vai simular o valor, então o valor nocado, então por isso que ele acabou criando esse cara aqui, esse release name. O chart ele pegou diretamente aqui do chart, então a gente tem o nosso nome definido aqui e ele pegou. A gente poderia estar definindo aqui o version e está falando para ele pegar do chart o version.

**[01:43]** E aqui, se a gente for dar um template, pronto. Opa, esqueci do Helm. Ele vai estar exibindo aqui para a gente a versão que a gente definiu, certo? Show de bola. Só por, eu quero falar um pouquinho sobre as funções, né? Então, vamos estar fazendo o seguinte. Aqui, eu vou estar falando para esse cara, eu vou chamar lower. E eu vou estar tirando esse comentário. E esse daqui, só para ficar mais intuito no nosso arquivo. E dentro aqui da nossa chave, eu vou estar recortando aqui esse value. E aqui dentro a gente vai estar chamando aqui uma função chamada lower. E vamos estar passando o nosso parâmetro, o valor que a gente pede. Nesse caso vai ser .Values.test.

**[02:36]** Vou dar um espaço aqui só para ficar legível. Agora a gente pode, vou dar um, vou dar um helm complete ponto. E, provavelmente, não mudou nada, porque a nossa variável, está a mesma, com uma pequena diferença. A gente conseguiu colocar tudo em lowercase, ou seja, em letras minúsculas. Então, você percebe aqui que a saída ficou tudo padronizado com letras minúsculas. Isso é só uma das funções. Uma outra ilusão que a gente pode estar fazendo é a replace. Então, a gente pode vir aqui e definir como replace, abrir e fechar chaves. chamar a função de replace e falar que a gente vai estar substituindo, opa, não Tá querendo ir, não?

**[03:40]** Tá entendendo meu teclado aqui, tá dando uma bugadinha, deixa. Eu copiar aqui, de um deu uma bugada ali, beleza. E aqui eu tô pegando todo o espaço e tudo substituindo aqui pelo if e. Vamos tá duplicando aqui o values.paste. Que é o nosso atributo. E se a gente rodar aqui de novo, um Realme. Pinplate. A gente vai ter a mesma função aplicada, que é o nosso valor. Percebe que quando a gente está pegando direto de balance. Ele não vai pegar o último contexto. Ele vai pegar o contexto que é dentro de balance. Perfeito? Outra coisa que a gente vai dar para fazer é o do pipe.

**[04:26]** Então vamos pegar aqui. E vamos definir. No if, pipe, vamos. Abrir e fechar a chave, vamos fazer um replace também. Então eu vou estar copiando aqui esses valores. Eu poderia ter copiado a variável stack, não tem problema, paste. E agora a gente vai trocar o pipe, eu vou colocar aqui que vai ser tudo lower, então. Se a gente vir aqui, pode terminar e fazer um real complete, ponto. Deixa eu só entender. O valor pode rodar de novo, perceba.

**[05:16]** Que ele fez o replace e ele. Deixou tudo em minúscula, então o pipe serve para isso. A gente está pegando. O valor que é processado na esquerda e passando para a função da direita. A. Gente, também pode fazer da ordem inversa. Então eu posso pegar esse replace aqui, jogar ele aqui. E o nosso lower, a gente jogar para cá. A gente vai salvar, vou limpar aqui, é um template, ponto. Perceba que ele teve o mesmo resultado. Só que com a diferença de que a gente inverteu a ordem de execução.

**[06:03]** Então você consegue estar utilizando essas funções dentro da. Expressão do GoTemplate para você estar fazendo alguma manipulação. Você quer padronizar que tudo seja letra minúscula. Você precisa garantir que seja tudo substituído de. Determinados caracteres e assim por diante. Bom, eu espero que você tenha gostado dessa aula e tenha aprendido algo. E sugiro novamente que você aplique esses conceitos aí no projeto. No seu ambiente local. Beleza? Obrigado até aqui. Até a próxima aula.

---

← [Go Template Parte 1](../m01-helm-na-pratica/f424-m01-a14-go-template-parte-1.md) · [Go Template Parte 3](../m01-helm-na-pratica/f424-m01-a16-go-template-parte-3.md) →
