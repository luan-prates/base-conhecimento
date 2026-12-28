---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Configurando Framework"
aula: 3
titulo: "Configurar o pestphp no laravel"
duracao: "03:01"
status: transcrita
conteudo_id: 11071
video_id: "bbd9e515-802b-40af-821e-589abd360d6b"
temas: []
---

# Configurar o pestphp no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Configurando Framework](f339-m08-configurando-framework.md)

← [Instalar o laravel 10](../m08-configurando-framework/f339-m08-a02-instalar-o-laravel-10.md) · [Produtividade extrema com php no vscode](../m08-configurando-framework/f339-m08-a04-produtividade-extrema-com-php-no-vscode.md) →

## Transcrição

**[00:00]** Eu deixei o nosso setup o mais enxuto possível para a gente fazer as configurações aqui bem manual, bem passo a passo. Obviamente a gente já poderia trazer esse esqueleto já com o patch todo configurado, mas a gente vai fazer isso aqui junto, exatamente como a gente já fez antes, então é bem fácil. Acessa a documentação do patch.php que é o nosso framework de teste, vem aqui na documentação e basicamente basta simplesmente seguir aqui. Eu vou copiar todas as dependências, ou seja, vou fazer a instalação do patch com todas as dependências, acessa o nosso terminal, passo a instalação do patch.php, beleza, fiz a instalação tudo certinho aqui, próximo passo, a gente pode dar um init conforme ele manda aqui na documentação, dou um init, vou fazer um commit, beleza, aí pego se a gente quer dar um start no GitHub, vou fechar com um no, que a resposta é full e beleza.

**[01:11]** Gerou as nossas configurações, gerou tudo o que ele precisa para rodar agora, então se olha aqui dentro de testes, aqui ó, nosso arquivo do patch, beleza, tudo certo. Se eu eventualmente tiver dado algum erro aqui, de não reconhecer as classes, fica tranquilo, depois a gente vai ver uma maneira de contornar isso, às vezes vai ser o code dar certo, às vezes ele dá uma bugada em relação a isso, ele não entende o que é que isso quer dizer, a função. Beleza, então o próximo passo agora é realmente testar, então a gente pega o binário que está dentro de vendor, bin, patch, então vamos copiar aqui ó, e vamos rodar. Veja que passou, tudo certinho, ele já traz aqui alguns testes de integração e teste unitário, teste de exemplo. É uma coisa que ele faz aqui, desse warning, que é importante a gente atualizar os nossos arquivos, esse arquivo aqui ó, esse phpunit.xml, então vamos configurá-lo.

**[02:06]** Para isso basta simplesmente passar "--migrationconfiguration", veja que ele atualizou, atualizou bonitinho. Se você conferir aqui no controlador de versão, o que ele atualizou, para ver o que aconteceu. Agora está tudo certo, se a gente rodar de novo, olha o patch aqui ó, veja que está funcionando. E se eu rodar um coverage, veja que já está funcionando, como o nosso setup tem o xdebug configurado, então já deu certo. Obviamente aqui alguns nem precisariam de ter testes, eles não precisam ter um test, um broadcast, etc, enfim, já tem aqui tudo configuradinho.

**[02:52]** Nosso ambiente de teste também está pronto. Esse é o que a gente precisa para dar continuidade. Então é isso aí, e bora para a nossa próxima aula.

---

← [Instalar o laravel 10](../m08-configurando-framework/f339-m08-a02-instalar-o-laravel-10.md) · [Produtividade extrema com php no vscode](../m08-configurando-framework/f339-m08-a04-produtividade-extrema-com-php-no-vscode.md) →
