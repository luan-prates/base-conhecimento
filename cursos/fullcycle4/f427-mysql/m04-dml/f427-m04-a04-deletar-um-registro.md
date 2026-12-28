---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 4
titulo: "Deletar Um Registro"
duracao: "01:28"
status: transcrita
conteudo_id: 19061
video_id: "e8dc47d3-5602-43cf-923e-047828a3c59a"
temas: []
---

# Deletar Um Registro

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [Editar Registro](../m04-dml/f427-m04-a03-editar-registro.md) · [Operadores de Comparação](../m04-dml/f427-m04-a05-operadores-de-comparacao.md) →

## Transcrição

**[00:00]** Então, da mesma forma que a gente pôde editar um registro, eu também posso, obviamente, deletar um registro. Também, obviamente, muito cuidado no WHERE. Então, o DELETE é bem fácil. Então, DELETE. Vou deixar aqui o maiúsculo para ficar uma nomenclatura legal. Pronto. Customers. E aqui eu passo o ID do registro que eu quero deletar. Estou utilizando o ID, mas poderia ser qualquer valor único. Porque se eu passo o valor que não é único, pode ser que tenha mais de um. Por exemplo, eu utilizo o nome. Vai deletar? Vai. Só que tiver dois valores com o mesmo nome, vai deletar os dois. E você pode ter consistência de registro. Então é interessante. Então aqui eu vou deletar o usuário. Cujo o Customer. Cujo o ID é igual a 4. Que é justamente esse que a gente persistiu aqui. Beleza? Então. Bem simples. Copio aqui.

**[00:47]** Vem aqui na minha ferramenta. Qualquer uma que eu quiser. E. Customer deletado. Se eu faço um SELECT estrito func de novo. Se eu tento pegar aqui apenas o 4. Ele vai dar um erro aqui porque esse cara não existe mais, mas ele não retorna nada porque não existe mais, e se eu retorno aqui todos, vai ver que esse registro 4 não existe mais, porque ele foi removido da nossa base. Então veja que o DELETE é bem simples, bem fácil, e aqui a gente utilizou o critério de comparação, utilizando a coluna ID, cujo valor seja igual a 4. Nunca esqueça de forma alguma esse WHERE.

---

← [Editar Registro](../m04-dml/f427-m04-a03-editar-registro.md) · [Operadores de Comparação](../m04-dml/f427-m04-a05-operadores-de-comparacao.md) →
