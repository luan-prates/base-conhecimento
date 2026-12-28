---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 12
titulo: "Implementando o método deletebyid do gateway de categoria"
duracao: "01:36"
status: transcrita
conteudo_id: 8427
video_id: "790e880f-eeab-4524-88b4-61e94f721fde"
temas: []
---

# Implementando o método deletebyid do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Testes integrados do método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a11-testes-integrados-do-metodo-deletebyid-do-gateway.md) · [Testes integrados do método findbyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a13-testes-integrados-do-metodo-findbyid-do-gateway.md) →

## Transcrição

**[00:00]** Olá, dando continuidade aqui então, na aula anterior a gente fez os dois testes do DeleteById, um acabou quebrando porque realmente ele é um teste dummy, porque a implementação do DeleteById não existe e não tinha no banco, mas agora a gente vai implementar ele. Então vamos vir aqui no nosso CategoryMySQLGateway, aqui a gente tem o DeleteById e o que a gente vai fazer primeiro é o seguinte, diz repository.existsById, passando o id, e esse cara a gente até pode colocar uma variável, anIdValue, que a gente vai utilizar ele novamente aqui. Então, se existe por id, diz.repository.deleteById Simples assim. Agora vamos executar os nossos testes.

**[01:06]** E legal, todos os testes passaram corretamente, implementamos o delete. E por que eu fiz aqui esse if? Porque se chamasse direto o delete para um id inválido, ele possivelmente retornaria uma exceção. Então a gente teria que tratar uma exceção de maneira diferente para evitar esse tipo de coisa, é mais fácil a gente fazer direto um existsById, e aí se existe de fato a gente manda um delete lá. Combinado? Espero que vocês tenham gostado e vejo vocês na próxima aula.

---

← [Testes integrados do método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a11-testes-integrados-do-metodo-deletebyid-do-gateway.md) · [Testes integrados do método findbyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a13-testes-integrados-do-metodo-findbyid-do-gateway.md) →
