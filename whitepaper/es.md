# VE · La verdad de un enunciado

Veritas Enuntiationis · P. Wang · 1.1.0 · 2026-12-15

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

## Resumen · Traducción automática, prevalece el original chino

Dos inspectores examinan la misma caja. Uno mira a través de un agujero y no ve ninguna pelota roja. El otro abre la tapa, quita el divider, comprueba cada compartimento y no encuentra bola roja. Ambos pueden decir honestamente “No vi ninguna bola roja”. Cuánta información nos dice sobre el contenido de la caja depende de lo que cubre la inspección.

VE (Veritas Enuntiationis) propone un procedimiento para adjudicar reclamaciones de verdad. Identificar el referente de una aserción, probar si el objeto o relación existe en el dominio especificado en el tiempo especificado, y registrar las condiciones de observación. Si no se puede completar una prueba, informe dónde se detuvo.

> Una proposición es verdadera si y solo si está anclada en una entidad que existe realmente en el dominio correspondiente.

El axioma establece las condiciones para la verdad. VE pregunta qué fundamento tiene un observador finito para juzgar una afirmación verdadera. Un objeto puede existir mucho antes de que alguien obtenga evidencia de ello. VE distingue los tiempos de existencia, observación y juicio.

Los cuatro dominios describen cómo las mentes finitas entienden la existencia. Los informes dan conclusiones separadas en la entidad, dominios simbólicos y observacionales. El dominio de los Reales marca lo que esos hallazgos dejan sin explotar. Completar una medición de un átomo no nos dice todo sobre él.

La primera tarea de ingeniería es aceptar una frase, comprobar afirmaciones atómicas, identificar evidencia faltante y repetir un juicio cuando llegan nuevas observaciones. Los capítulos 8-14 desarrollan la teoría y el diseño futuro de un repositorio de verdad y un hipergraph de verdad. Tampoco es un requisito previo para un juicio único.

Palabras clave · evaluación de la verdad, anclaje, cadenas de fenómenos, cuatro dominios, circularidad, repositorio de la verdad, hipergrafía de la verdad

## 1. ¿Por qué importa la verdad?

### 1.1 La vulnerabilidad de la cognición humana

Alguien que siempre ha creído que todo el mundo debe casarse puede citar expectativas parentales, costumbres locales y muchos matrimonios felices. Pregunte qué significa “deber” y la reclamación debe ser reformulada.

“Mis padres esperan que me case” se refiere a personas particulares y su conducta. “En esta comunidad las personas solteras se enfrentan a la exclusión” describe una relación social probable. “Todo el mundo debe casarse” propone una norma. Incluso si ambas descripciones son verdaderas, no implican la norma. Necesitamos identificar sus valores o instituciones y a quién gobierna.

El lenguaje nos permite heredar la experiencia que nunca tuvimos. Podemos heredar una conclusión y perder las condiciones en que depende. VE comienza recuperando esas condiciones.

### 1.2 Cómo las alucinaciones amplifican el problema

Un modelo de lenguaje puede convertir «aquí se suele hacer» en «aquí hay que hacerlo» e inventar una historia plausible de la supuesta regla. El relato puede parecer completo aunque no haya constancia de tal obligación.

La generación rápida facilita la repetición de locales no comprobados. Un segundo artículo cita el primero y un tercero cita el segundo. Los lectores pueden contar con tres fuentes independientes aunque no se haya realizado ninguna nueva observación.

### 1.3 De la creencia individual al juicio público

La gente equivoca la creencia por el conocimiento. Los investigadores pueden contar citaciones como réplicas. Las instituciones pueden confundir informes internos con el mundo que describen. Las conclusiones circulan mientras que los caminos por los cuales fueron probados se vuelven difíciles de reconstruir.

¿Quién estuvo involucrado, cuándo y según qué observación? ¿Qué podría comprobar otra persona siguiendo el mismo camino? ¿Qué partes sólo pueden confirmar la persona interesada?

## 2. ¿Qué pueden responder las herramientas existentes?

### 2.1 El alcance de la verificación de hechos

Un informe dice “A estaba presente, así que A presidió la reunión.” Encontrar A en la lista de asistencia y confirmar que la reunión tuvo lugar aún deja sin probar la relación principal. ¿Quién lo presidió? Necesitamos registros que identifiquen el comportamiento real de la reunión.

El valor de un cheque parcial depende de su objetivo. Después de comprobar las entidades individuales, verifique los predicados, la dirección, el alcance y los locales implícitos. VE enumera estas relaciones explícitamente.

### 2.2 Search and retrieval-augmented generation

Generación aumentada por recuperación (RAG) permite a un modelo consultar material externo. ¿Un documento recuperado se refiere a esta reunión? ¿Registra un plan o lo que realmente pasó? ¿Hay varios documentos que compartan una fuente?

Una agenda puede nombrar A como la silla deseada mientras que los minutos registran que B tomó el control. Ambos documentos pueden ser exactos. Destinguir el plan del evento antes de declarar una contradicción. Material de recuperación. Pruebas de ajudicación que afirman que soporta.

### 2.3 Inferencia válida y verdaderos locales

“Todos los presentes presidieron el encuentro” y “A estuvo presente” implican “Un presidente del encuentro”. Un asistente que no lo presidió refuta la primera premisa.

Este argumento ya no puede establecer la conclusión. A puede que todavía haya presidido la reunión. Mira lo que hizo A. Una premisa falsa, una inferencia inválida y una conclusión falsa son tres problemas diferentes.

### 2.4 Los límites de la coherencia

Las declaraciones congruentes mutuas pueden descender de un solo borrador equivocado. La coherencia ayuda a exponer las contradicciones, pero no puede establecer que ocurrió el evento denunciado. VE traza dependencias para distinguir observación independiente, repetición y prueba circular.

## 3. Donde comienza VE

### 3.1 De la coherencia al anclaje

Cuando usted está seguro de que una declaración es verdad, ¿qué exactamente ha establecido?

Considere “Este sello es válido”. Inspeccione el sello físico para determinar su existencia. Consulte las normas, la autorización y el plazo de validez aplicables para determinar su efecto jurídico. Sólo su usuario puede confirmar si ver que era tranquilizador. Una frase puede provocar tres pruebas diferentes.

La anclaje es una correspondencia trazable entre una aserción y un objeto o relación particular. Identificar el referente, dar criterios para reconocerlo y especificar qué evidencia apoyaría o descartaría la afirmación. Un nombre por sí solo suministra a los candidatos.

### 3.2 Lo que VE se compromete a hacer

Cada fallo debe dejar constancia de que un lector puede seguir la propuesta, su descomposición, sus locales, sus pruebas y el intervalo por el cual se mantiene.

Las pruebas públicas deben indicar sus métodos y límites. Un tercero puede verificar las palabras de alguien pero no puede confirmar sus sentimientos en su nombre. El capítulo 7 describe el procedimiento. El Apéndice C da una lista de verificación corta.

### 3.3 VE y teorías de la verdad

Estas preguntas ubican el VE en relación con otros enfoques. No son relatos completos de esas teorías.

|Enfoque|Nueva pregunta para VE|
|---|---|
|Correspondencia|¿Cómo pueden otros localizar el hecho y comprobar la correspondencia?|
|Coherencia|¿Qué pruebas pueden ser verificadas independientemente de las creencias que se apoyen mutuamente?|
|Pragmatismo|¿Qué afirmaciones apoya el éxito práctico?|
|Redundancia|Si “es verdad” se puede omitir, ¿qué evidencia requiere la declaración restante?|
|Convención de Tarski T|Una vez especificadas las condiciones semánticas, ¿cómo puede un juez obtener, registrar y revisar pruebas?|

VE se centra en lo que la persona que hace un juicio puede hacer. ¿Qué ha sido probado exactamente?

## 4. Axiomas básicos

### 4.1 El axioma de VE

> Una proposición es verdadera si y solo si está anclada en una entidad que existe realmente en el dominio correspondiente.

El referente de la “entidad” depende del dominio. El dominio de la entidad comprende Wu y Li. Los constructos simbólicos y las experiencias de primera persona tienen sus propios criterios de existencia.

«El gato está sobre la alfombra» implica tres anclajes. Tanto el gato como la alfombra existen físicamente y poseen determinaciones teóricas identificables por una cadena de fenómenos. Señalar al gato y describir los rasgos que lo distinguen son dos maneras de identificar al mismo animal. El tercer anclaje es el espacio ocupado en este caso. El atributo espacial es una entidad teórica que remite al espacio mismo.

Si la alfombra cubre al gato, se conservan los tres anclajes pero puede cambiar el valor de verdad. Aquí «sobre» exige que el cuerpo descanse en la cara superior de la alfombra. La altura aparente en una imagen no demuestra ese apoyo.

On(c,m,s,Te) vincula al gato c, la alfombra m, el espacio s y el tiempo Te. La relación codifica los papeles, la dirección y las condiciones de la prueba. E designa la configuración espacial así identificada. Registrarla no exige postular una cuarta entidad independiente.

El axioma se refiere a la verdad metafísica. Un procedimiento puede reportar la verdad observada y otros hallazgos en condiciones declaradas. Un objeto puede existir sin un nombre. Nuestra capacidad para justificar una reclamación sobre ella depende de cómo nos nombremos, observamos y probamos.

### 4.2 La función de la verdad

Deja que P sea una afirmación inequívoca, R su dominio, Te el tiempo de existencia y al momento de la observación. Después de la comprobación de circularidad, la verdad observada tiene la siguiente condición.

`True_obs(P,R,Te,To) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te) ∧ Witnessed(E,R,Te,To)]`

Entity especifica el objeto o la configuración y los criterios para identificarlo. Exists afirma que obtiene en el momento de destino. Testigo requiere evidencia obtenida en To que apoye esta afirmación sobre Te. Ambas veces deben ser recuperables del registro.

Una fotografía puede ser examinada más tarde. Explique cómo se lleva en la escena en el momento de la exposición. Verlo hoy no puede establecer que la escena persista hoy. T_judge registros cuando el juicio fue hecho y está fuera de la condición de verdad.

#### Tres resultados y sus motivos

Cada interpretación admite tres resultados, verdadero, falso o indeterminado. Una vista sencilla puede separar lo confirmado de lo demás. El detalle debe distinguir entre refutación e insuficiencia de pruebas para decidir si procede retirar la afirmación u observar más.

|Pruebas|Resultado|Detalles obligatorios|
|---|---|---|
|Referencia identificada y suficiente evidencia positiva|Verdadero|Pauta de observación y alcance|
|Referencia identificada y exclusión suficiente|Falso|Método, alcance y tiempo de exclusión|
|Referente sin identificar|Indeterminado|Intentos de identificación|
|Existencia no establecida ni excluida|Indeterminado|¿Por qué la prueba de existencia es incompleta?|
|Deducción verificable pendiente de observación|Indeterminado|Suspender el juicio e indicar la deducción y la prueba.|

Registre ambas razones cuando se aplican las dos últimas filas. La suspensión conserva una predicción que vale la pena perseguir sin asignar una probabilidad. Una observación genuina puede bastar cuando responde plenamente a la pregunta.

Comienza con el átomo positivo. Para “No hay bola roja en la caja”, prueba para una pelota roja en esa caja al mismo tiempo. Encontrar uno hace el original falso. La exclusión adecuada lo hace realidad. La incertidumbre deja la negación indeterminada también.

### 4.3 El axioma anticircularidad

#### 4.3.1 ¿Qué invalida un argumento circular?

Si A descansa solamente en B y B sólo en A, después de que las dependencias nos devuelven al principio. Cien retellings que intervienen no añaden apoyo independiente.

VE examina los motivos para la prueba. La recuperación, el movimiento periódico y la interacción mutua son temas legítimos. Una cadena totalmente cerrada sin ancla independiente falla el control preliminar como lógicamente inválido. Ese hallazgo se refiere al argumento. No puede por sí misma hacer la proposición falsa.

#### 4.3.2 Cómo comprobar la circularidad

Trace dependncies from the assertion to premises, sources and observations. En cada ciclo, inspeccionar cada nodo para ramas que conducen a pruebas independientes. Revise cada ciclo en el que depende la conclusión.

|Check|Procedimiento|
|---|---|
|Traversal|Registre los nudos en cada camino. Detenga una rama para revisitar un nodo y examinar las ramas restantes.|
|La independencia|Un ancla debe apoyar de forma independiente la premisa pertinente. No puede depender de su validez en la conclusión dentro del ciclo.|
|Dominio y tiempo|Los anclajes públicos deben pertenecer a la entidad o dominio simbólico. Compruebe el tiempo de destino, tiempo de observación, versión y validez. La experiencia privada no puede sustituir un registro público.|
|Invalidación|Los registros incompletos, caducados o lógicamente inválidos no pueden servir de fundamento. Marcar material perdido explícitamente.|

A depende de B, B de A y B también cita X. Si X conduce a través de Y y Z de vuelta a A, el bucle simplemente ha crecido. Si X apoya independientemente la premisa pertinente, el ciclo puede pasar el cheque preliminar. Probando la aserción sigue siendo.

#### 4.3.3 Probando una reivindicación de legitimidad

“La institución X es legítima porque todo el mundo lo acepta”. “Todo el mundo lo acepta porque es legítimo.” Si cada uno es la base única para el otro, el argumento se detiene en el cheque preliminar.

Una encuesta independiente puede determinar que una proporción de una muestra expresada aprobación durante un intervalo. Extender esto a todo el mundo requiere evidencia de cobertura. De la aprobación a la legitimidad necesitamos una norma declarada. Una fuente independiente resuelve sólo la dependencia que apoya.

## 5. Tiempo y verdad

### 5.1 Cómo la verdad puede cambiar

Los objetos cambian. Las pruebas disponibles también cambian. Registre estos cambios por separado.

A las nueve una caja contiene una bola roja. A las diez alguien se lo quita. Al mediodía un inspector recupera ambas grabaciones. Las sentencias para nueve y para el tiempo después de la expulsión pueden diferir porque las reclamaciones se refieren a diferentes tiempos.

Ahora mantén nueve fijos. Un divider oscurece la primera vista. El inspector informa “indeterminado”. Otra grabación simultánea revela la pelota. Las pruebas disponibles cambiaron. La reevaluación no ha causado un segundo cambio en la caja a las nueve.

“Posiblemente invariante” marca una propuesta apoyada de que su teoría sugiere puede seguir manteniendo dentro de los límites establecidos. Esto no añade nuevo veredicto. Las pruebas posteriores pueden reducir su alcance. Un hallazgo pasado no garantiza la confirmación futura.

### 5.2 Tres veces mástil

|Hora|Notación|Pregunta|
|---|---|---|
|Existencia|T_exist|¿En qué momento o en qué intervalo obtiene el objeto o relación?|
|Observación|T_observe|¿Cuándo se obtuvo evidencia de ese intervalo?|
|Fallo|T_judge|¿Cuándo se tomó la decisión y con qué versiones de reglas y materiales?|

Para una grabación realizada a las nueve y revisada al mediodía, identifique al observador. Registro de captura e inspección por separado. Marcar las observaciones ausentes explícitamente. Nunca sustituya el tiempo de generación de informes.

“¿Qué evidencia tenían los investigadores en 1880?” y “¿Qué podemos verificar sobre 1880 hoy?” permiten diferentes pruebas. Los experimentos posteriores pueden informar de una prueba retrospectiva sin convertirse en parte de la evidencia histórica disponible entonces.

## 6. Los cuatro dominios

> Los observadores finitos pertenecen al mismo mundo que buscan comprender.

No podemos salir del universo para observarlo. Las personas utilizan cuerpos e instrumentos para observar, lenguaje para describir y pueden sentir dolor directamente. Una futura IA con estas capacidades seguirá siendo parte del mundo físico.

¿Qué se puede probar públicamente? ¿Qué tiene en un sistema simbólico? ¿Qué puede confirmar sólo la persona que lo experimenta? ¿Qué queda sin explotar después de los tres juicios? Los cuatro dominios delimitan estas preguntas. El dominio de la entidad comprende Wu y Li. Los dominios simbólicos y observacionales tienen sus propios criterios.

### 6.1 El dominio de las entidades

#### 6.1.1 Pruebas públicas

VE supone que el universo existe y que nosotros que lo observamos somos parte de él. Cada observación real presupone este mundo. La existencia del universo por sí sola no puede establecer que existe un objeto particular. Esa pregunta requiere observación.

Otro observador debidamente equipado debe ser capaz de identificar al árbitro, examinar el método, obtener o verificar registros e informar si el resultado está de acuerdo. Los registros independientes sobrevivientes pueden apoyar el examen de un evento indiscutible.

#### 6.1.2 Entidades físicas y teóricas

Wu es la totalidad de las entidades físicas. Li es la totalidad de las entidades teóricas. La misma manzana existe físicamente y se puede entender como una entidad teórica especificada por atributos probables. La distinción nos permite preguntar cómo existe el objeto y cuáles son los fundamentos de nuestra cuenta teórica.

Una entidad teórica debe llevar a través de una cadena de fenómenos a propiedades o procesos físicos. Para un campo gravitacional, explique cómo su descripción teórica se relaciona con el movimiento mensurable. No establecer el enlace.

#### 6.1.3 Cadenas de fenómenos

Una cadena de fenómenos conecta una entidad teórica a eventos y mediciones verificables independientemente. Observaciones, condiciones, registros reales y desviaciones que requerirían la reconsideración.

Muchas explicaciones encajan en una manzana caída. Si dos predicen los mismos registros, esos registros por sí solos no pueden decidir entre ellos. Mantenga esa limitación visible.

#### 6.1.4 Donde comienza el dominio simbólico

Escribe la palabra china para manzana en papel. La tinta, el significado de la palabra y la manzana sobre la mesa son objetivos distintos. Borrar la tinta deja intacta la manzana. Una entrada de diccionario no prueba nada sobre el contenido de la tabla.

#### 6.1.5 Los otros tres dominios

Alguien levanta una manzana, ve su color y dice “Esto es rojo”. El acto implica un proceso físico, una experiencia y un nombre. Podemos medir la luz reflejada bajo condiciones controladas y preguntar qué tipo de color utiliza la persona. Ninguna prueba otorga acceso a la experiencia de esa persona o agota la manzana.

### 6.2 El dominio simbólico

#### 6.2.1 Alcance de un sistema de símbolos

Aquí se pueden examinar palabras, notación matemática, reglas institucionales, personajes ficticios y tramas. Especifique el idioma, las reglas, el trabajo o la edición. Los caracteres que comparten un nombre pueden diferir entre las obras.

#### 6.2.2 Posición y coherencia reconocidas

Localice el objeto dentro del sistema elegido. Compruebe las definiciones, reglas y contexto. Para establecer que un evento ocurrió en una historia, encontrar apoyo textual. La libertad de contradicción por sí sola no puede establecer que el autor lo escribió.

#### 6.2.3 Independencia de la verdad simbólica

En una historia que define los unicornios como caballos con un cuerno, la definición es compatible con “Los unicornios tienen un cuerno”. En una búsqueda de tales animales en la naturaleza la definición simplemente ayuda a establecer criterios de búsqueda.

#### 6.2.4 Riesgos de construcción simbólica

Un símbolo puede tener una historia, una definición precisa y muchas descripciones mutuamente consistentes. Contando descripciones como observaciones independientes confunde tipos de pruebas.

#### 6.2.5 Procedimiento

Arreglar el sistema y la versión, identificar el referente y comprobar las reglas y el texto. Evaluar cualquier reclamación adicional sobre objetos físicos o eventos por separado en el dominio de la entidad.

### 6.3 El dominio de la experiencia vivida

#### 6.3.1 Experiencia de primera persona

¿Qué me está pasando ahora? El dolor, la ira, los sueños, los recuerdos y los deseos pueden experimentarse directamente. “Yo soñé que el agua de mar inundaba la habitación” puede ser exacta incluso si la habitación se quedaba seca.

#### 6.3.2 Confirmación

La persona interesada juzga el intervalo especificado. Confirmación de que la experiencia ocurrida da verdad, confirmación de su ausencia da falsedad, e incertidumbre da indeterminado. Un recuerdo posterior es un nuevo informe. No borra una anterior.

#### 6.3.3 Privacidad

“Dijo que estaban sufriendo” y “Un dolor sentido” difieren en quién puede confirmarlos. Una grabación autorizada puede apoyar la primera. Ni las grabaciones ni los indicadores fisiológicos hacen de un tercero el tema de la experiencia. El repositorio público excluye los registros de experiencia privada.

#### 6.3.4 Procedimiento

Identificar el tema, el contenido y el tiempo de la experiencia. Un tercero informa “indeterminado” por falta de acceso de primera persona. Los sujetos pueden confirmar de inmediato o guardar registros privados. La gramática de primera persona es una pista. “Yo” dentro de una cita puede referirse a alguien más.

#### 6.3.5 Experiencia dentro de un mundo simbólico

VE permite temas de experiencia dentro de una narrativa. Supongamos que Gwen se siente enojado en la historia pero otro personaje cree que está tranquila. Ambas reclamaciones pueden aguantar. Uno se refiere a la experiencia de Gwen y el otro un juicio sobre ella.

Un procedimiento público puede verificar cómo el texto representa a Gwen sin ocupar su posición de primera persona. La empatía durante la lectura pertenece al lector. Destinguir la experiencia del personaje, la cuenta del autor y la experiencia del lector.

#### 6.3.6 Observación y dominio observacional

La verdad observada puede ser reportada en los tres dominios adjudicables. El dominio observacional se refiere únicamente a la experiencia de primera persona. Reconocer un informe de experiencia no puede establecer que un modelo en sí tiene esa experiencia.

### 6.4 El dominio de lo real

#### 6.4.1 Lo que queda sin explotar

Especifique una medición en un átomo con un instrumento, precisión y límites de error. ¿Conseguimos suficiente evidencia para responder a la pregunta? ¿Podría el átomo tener propiedades de las que nunca hemos pensado preguntar?

La primera respuesta puede ser sí. No resuelve la segunda pregunta.

#### 6.4.2 Un experimento de pensamiento sobre los números de serie

Imagínese que Dios le dio a cada átomo un número de serie y que los átomos numerados y no numerados producen resultados idénticos bajo cada observación disponible actualmente para nosotros. ¿Pueden presentar mediciones descartar tales números? Si no pueden, ¿qué justificaría decir que los números existen?

Imagina una civilización con un lenguaje desconocido para los átomos. La traducción puede revelar diferentes términos para una propiedad o la capacidad de distinguir estados idénticos a nuestros instrumentos. Compare lo que cada civilización puede discriminar.

#### 6.4.3 La condición de inagotable

VE toma la inagotibilidad de las cosas físicas como premisa acerca del conocimiento finito. Los números de serie ilustran los límites de la observación sin establecer su existencia. Una nueva palabra no necesita nombrar una nueva propiedad física.

El observador es responsable de la parte cubierta por las pruebas. El éxito en una prueba no puede establecer que todo sobre el objeto ha sido agotado.

#### 6.4.4 Límites del informe

Considera la ira otra vez. Podemos registrar cambios corporales, analizar la palabra y dejar que el sujeto confirme la experiencia. VE llama lo que queda sin agotar por estas descripciones el dominio del Real.

No hay cuarta columna de veredicto. Identificar evidencia faltante cuando está ausente. Especifique la pregunta contestada cuando una prueba tenga éxito. Ninguna tarea requiere asignar la verdad a todo lo que queda.

## 7. Cómo funciona VE

El procedimiento comienza con una propuesta y termina con un informe revisible sobre sus afirmaciones. Un ejemplo va por todas partes.

> El actual rey de Francia es calvo.

### 7.1 Verificación preliminar de la circularidad

Preserve the sentence and its known grounds. Trazar sus dependencias. El título “rey” no puede por sí mismo establecer un actual titular de la oficina. Cuando un nodo repite, compruebe anclas independientes menores de 4.3.2 antes de decidir parar.

### 7.2 Entra en la proposición

Fijar “presente” al tiempo previsto, aquí 2026. Preguntamos acerca de un titular real de la oficina y por separado sobre el título en idioma. Un papel de etapa o una figura histórica requeriría una lectura diferente.

### 7.3 Descomponer la aserción

|ID|Afirmación atómica|Examen y requisito previo|
|---|---|---|
|A1|Francia tiene un rey reinante en 2026.|Comprobar el papel, país y período para un titular real.|
|A2|Ese titular es calvo.|Identificar a una persona particular a través de A1 antes de probar este atributo.|
|A3|“Rey de Francia” es un título histórico identificable.|Localízalo en uso histórico y lingüístico.|

A3 revisa el idioma de la frase. Se establece que el título es significativo pero no puede establecer A1 o sustituir A2.

Preserve negación, cuantificadores, condiciones y dirección. “No todo el mundo está de acuerdo” no puede ser descompuesto en “Todo el mundo discrepa.” Listar lecturas alternativas y dar razones para cada uno.

### 7.4 Buscando anclas

Para afirmaciones públicas, busque identificadores, dominios, tiempos y versiones. Compruebe los roles y la dirección de los participantes para las relaciones. Para experiencias siguen 6.3 sin consultar un registro público de experiencias privadas.

|Resultado|Siguiente paso|
|---|---|
|Registros válidos|Compruebe si su definición y la ruta de prueba se aplican aquí.|
|No hay coincidencia|Prueba un nuevo ancla. Grabar una identificación provisional o explicar el fracaso.|
|Expirsión de los gastos|Retener la versión anterior y comprobar el anclaje y la existencia de nuevo.|

¿De dónde viene el primer registro? Asume un observador libre de alucinaciones en este caso, una cámara funcional y una vista identificable de la Tierra. Una imagen genuina puede apoyar “La Tierra existió cuando la imagen fue capturada.” No se requiere entrada previa para la Tierra o prueba fresca del universo.

Estas son suposiciones explícitas. Si todo lo que tenemos es una imagen etiquetada “Tierra” y no puede distinguir una fotografía de una simulación, registre esa brecha. Cuando hay una razón específica para dudar de una observación, reabrir el paso pertinente.

### 7.5 Prueba de la existencia

Un título puede identificar un papel histórico. Para poner a prueba a un titular en 2026, examine la institución y sus titulares durante ese intervalo. Los titulares anteriores ayudan a identificar el papel.

Distinguir el establecimiento, la exclusión suficiente y la incapacidad para decidir entre ellos en el momento de destino. Informe el tercero como indeterminado. Estado por qué la prueba de existencia sigue siendo incompleta y qué material falta.

Considere una previsión de una ocultación basada en un modelo orbital probado y datos observacionales. Podemos comprobar el modelo, las condiciones iniciales y la derivación por adelantado. Si este evento realmente ocurrió sigue siendo indeterminado. Marcarlo como suspendido y dar el tiempo predicho, ubicación y observación requerido. Incluso un pronóstico bien fundado espera la observación. Los datos perdidos no pueden establecer la no aceptación.

### 7.6 Reporting the verdict

El ejemplo de calibración asume que no corresponde en 2026 ilustrar cómo funciona una premisa de existencia. Una investigación real requeriría registros institucionales y de tenencia verificables.

|Afirmación|Dominio|Resultado|Motivo|
|---|---|---|---|
|A1 Existe un titular|Entidades|Falso|El cargo está identificado pero vacante en este ejemplo.|
|A2 El titular es calvo|Entidades|No aplicable|A1 es falso. No hay una persona identificada para esta prueba.|
|A3 Existe el título|Simbólico|Verdadero|El título tiene un significado definido en este contexto.|

«No aplicable» indica una comprobación omitida sin asignar un valor de verdad a A2. No hay afirmaciones sobre vivencias. Si la frase presupone un titular actual, es falsa en el dominio de las entidades. El resultado simbólico es compatible con ello. Otras lecturas se registran por separado.

#### Informe mínimo

Retener la frase, fuente, lectura, átomos y dependencias. Para cada artículo da su dominio, ancla, criterios de identificación, método, evidencia y límites. Grabar las tres veces, grabar y reglas de versiones, pasos reproducibles y razones para los cheques perdidos.

Informe cada dominio por separado. Una interfaz puede foreground el dominio de la entidad sin sobrescribir a los demás.

#### ¿Dónde van los registros?

La primera etapa sólo necesita la frase, átomos, registros de anclaje e historia de juicios. Reevaluar cuando llegue la evidencia, reteniendo registros anteriores. Los argumentos incompletos, suspendidos o inválidos no pueden proporcionar motivos afirmativos. Los sujetos confirman las experiencias inmediatamente o las mantienen privadas.

En VE Engine 0.1 se agrupan bajo «indeterminado» el anclaje fallido, la suspensión y la falta de acceso al proceso de evaluación, conservando los motivos. La revisión pendiente indica progreso, «no aplicable» indica una prueba omitida y la invalidez lógica califica el argumento. Ninguna añade un valor de verdad.

## 8. Estructura y apertura del repositorio de verdad

### 8.1 Propósito y límites

Este es un diseño futuro. Un juicio inicial puede comenzar desde observaciones crudas. Un repositorio compartido se vuelve útil cuando los anclas son reutilizados y las dependencias entre juicios deben ser rastreadas.

¿Existe la caja A? ¿Cuán grande es? ¿La bola roja está dentro? Las tres preguntas pueden reutilizar un identificador. Dimensiones y la posición de la bola todavía necesitan pruebas separadas.

Almacene anclas de entidad probada y relación en el repositorio. Almacene proposiciones, átomos, anclas y juicios por separado, vinculados por identificadores. Una frase puede producir varios átomos y cada átomo múltiples juicios. Preserve informes anteriores. Enlace material externo y observaciones originales por procedencia.

### 8.2 Almacenamiento estructurado de anclas

|Campos|Índice|
|---|---|
|Identidad|EID único, nombre, dominio, tipo y criterios para distinguir los nameakes.|
|Definición|Criterios de reconocimiento. Para las relaciones incluyen el tipo, los participantes y el orden de roles.|
|Prueba|Método, alcance, fuente, estado de existencia, límites de observación y trayectoria independiente de revisión.|
|Tiempo y versiones|Tres marcas, vencimiento, versión de registro, versión de reglas y predecesor.|

Buscar por nombre, tiempo, dominio o identificador. Incluso los nombres coincidentes requieren cheques de definiciones y tiempos. Grabar a los participantes en una relación difiere de realizar inferencia sobre una conexión multiway.

### 8.3 Historia de la versión

Append reviews under the existing identifier. Mantener evidencias y hallazgos anteriores, explicando cambios. Cuando el registro original se refiere a un objeto diferente, crear registros separados en lugar de reasignar silenciosamente un identificador.

Detenga la reutilización automática al expirar. El costo requiere revisión sin implicar desaparición. Si el último registro es inválido, nunca caer silenciosamente de nuevo a un registro positivo anterior.

### 8.4 Apertura y portabilidad

Cuando los lectores sólo pueden ver el veredicto, sin saber quién juzgó qué, cuándo y por qué motivos, el repositorio corre el riesgo de convertirse en una autoridad. Los registros públicos requieren cuatro capacidades.

|Capacidad|Qué puede hacer un revisor independiente|
|---|---|
|Query|Lea anclas públicas, caminos de prueba e historia sin miembros designados.|
|Mirror|Copiar todos o parte de los registros para revisión offline.|
|Migrar|Parse publicó formatos e intercambia registros entre implementaciones.|
|Verificar|Trace actualizaciones y explicar acuerdo o desacuerdo.|

Separar definir un objeto para establecer su existencia. Las entidades teóricas requieren cadenas de fenómenos. Revise cada estructura de soporte para circularidad. Documente pruebas incompletas. Declarar los límites de la revisión pública si no se puede publicar material.

### 8.5 Nodos distribuidos y consenso sin una autoridad central

Los individuos y las organizaciones pueden dirigir sus propios nodos. Un nodo puede trabajar independientemente en su alcance elegido si apoya juicios, consultas e informes.

Si dos nodos discrepan sobre una bola roja, primero compruebe la caja y el tiempo. A continuación, compare la cobertura, oclusión, cambios en los contenidos y versiones de grabación. Los votos no pueden llenar ninguna de estas lagunas.

Grabar cuando surgió la discrepancia, las versiones y ambos caminos. Apéndice una resolución manteniendo el desacuerdo. Los ganglios pueden alinearse asincrónicamente.

Al menos, cada parte debe saber cómo revisar el juicio del otro. Incluso cuando el desacuerdo permanece, deben ser capaces de localizar el paso en que surgió.

## 9. Evolución y recalibración

### 9.1 Estimación del almacenamiento

Define las entidades, relaciones y versiones mantenidas por un nodo. Con N registros activos promediando los bytes B, almacenamiento activo crudo es N × B.

Un billón de registros a 2 KB requieren aproximadamente 2 TB en unidades decimales, excluyendo índices, versiones históricas, copias de seguridad, réplicas y evidencia original. Este ejemplo estima la capacidad sin pretender medir todos los conocimientos humanos. Los recuentos de la relación pueden crecer más rápido que los conteos de las entidades.

### 9.2 Tres capas de verificación

|Layer|Trigger y responsabilidad|
|---|---|
|Caché de acceso frecuente|Reutiliza los registros no explorados cuando el objeto, relación, dominio, tiempo y la versión coinciden.|
|Verificación profunda|Repita el examen por falta, expiración, cambio de condiciones o disputa.|
|Verificación continua|Revise los cambios de caducidad o externos, las versiones del apéndice y invalide los caches afectados.|

Un golpe de caché reduce el costo de recuperación sin extender la validez. Medir latencia, reutilizar los registros vencidos y retestar los costos por separado.

### 9.3 Revisión de los límites de un procedimiento

Revisar reglas cuando un objeto desafía la clasificación, los cambios en la realidad no pueden explicar hallazgos incompatibles con el tiempo o el mismo camino falla repetidamente. Si las notas aisladas pierden la estructura temporal identificando una melodía, revisitar la representación.

Grabar las condiciones de anomalía y reproducción, proponer una corrección local, conservar ambas versiones para revisión independiente y archivar la antigua regla una vez validado el cambio. Los ganglios pueden modificar los procedimientos dentro de este ámbito sin adquirir autoridad para reescribir los axiomas.

### 9.4 Timestamps and rule changes

La versión juzga por separado de las reglas. Preservar tanto las pruebas como las reglas en uso en el momento permite a los revisores distinguir cambios en el objeto, la evidencia y el método.

## 10. El hipergrafo de verdad

### 10.1 ¿Por qué usar un gráfico?

Recuperar entradas sobre Marte y la vida juntos no establece la vida en Marte. Definir cómo reconocer la vida, el área y el período bajo investigación, y si los registros apoyan la conexión espacial y temporal propuesta.

Supongamos que un nuevo proceso muestra algunos signos de vida pero carece de una característica requerida por una categoría existente. ¿Debemos revisarlo, crear una categoría o aplazar la membresía? ¿Cómo se forman conceptos, corregidos y vinculados a juicios afectados por una revisión?

### 10.2 Repositorio e hipergrafía

El repositorio conserva registros verificables. El hipergrafo hace explícitas conexiones, membresía, dependencias y derivaciones. Pueden compartir identificadores y almacenamiento mientras sirven diferentes preguntas.

|Pregunta|Donde mirar|
|---|---|
|¿Quién ha probado esto, cuándo y con qué versión?|Anchor records and version history.|
|¿Qué roles vinculan a estos participantes en una relación?|Hiperedges y plantillas vinculadas al registro de relación.|
|¿Qué debería ser probado si la evidencia falla?|Sendas de dependencia para los ganglios afectados e hiperaristas.|

Un registro de relación puede enumerar a muchos participantes. El hipergrafo también soporta traversal por papel, enlaces a través de dimensiones y controles de dependencia. El recuento de campo por sí solo no explica la distinción entre relaciones binarias y multiway.

### 10.3 Definición

> Un hipergrafo de verdad es una estructura extensible de cartografías entre Wu y Li, vinculadas por hiperaristas, generadas a través de meta-mappers y limitadas por la evaluación de la verdad.

Ancla un mapeo antes de confiar en él en la inferencia. Un enlace propuesto puede preceder a la búsqueda de una prueba, pero sigue siendo un candidato hasta que se comprueba. El enlace no puede servir como su propia prueba.

## 11. Fundamentos ontológicos

### 11.1 Wu

¿Todavía hay una manzana invisible en el árbol? ¿Podemos juzgar “Esta manzana está ahora en el árbol” verdad? La primera pregunta se refiere a un objeto, la segunda una afirmación y sus fundamentos. Sus condiciones de respuesta pueden diferir.

Wu incluye todas las entidades físicas, incluyendo los cuerpos de observadores, sus instrumentos y procesos físicos en curso. Las cosas pueden preceder tanto sus nombres como las teorías sobre ellos.

> Una cosa en sí no necesita ancla. Cada propuesta sobre ella lo hace.

### 11.2 Li

Li es la totalidad de las entidades teóricas. Símbolos Express Li. Destinguir el signo de su referente. Las palabras “campo agravante” pueden ser borradas o desperdiciadas. Revisar la teoría requiere identificar un problema en las mediciones, razonamiento o condiciones de aplicación.

Las construcciones puramente simbólicas están excluidas de Li. La genealogía de un personaje ficticio y la historia coherente pueden resolver preguntas textuales. Una entidad teórica requiere un vínculo verificable por separado con los fenómenos físicos. Retengan candidatos insuficientemente apoyados fuera de Li.

“Validated Li” enfatiza que una determinación ha aprobado las pruebas necesarias para la inferencia en condiciones específicas. Retirar una aplicación cuando exceda ese alcance.

### 11.3 Observadores

> En cada observación, las cosas físicas observan cosas físicas.

Los observadores utilizan cuerpos, instrumentos y signos para extraer Li de fenómenos. Pueden estudiarse a sí mismos. Investigar la actividad neuronal, explicar la palabra “dolor” y confirmar el dolor presente son tres actos diferentes.

La gente puede extraer diferentes determinaciones del mismo fenómeno. Uno estudia la madurez, otro la trayectoria de una manzana caída. Tampoco tiene que agotar cada propiedad para hacer un juicio verificable.

### 11.4 Probando un mapeo entre Wu y Li

Una explicación puede dar cabida a cada caso conocido sin proporcionar una prueba independiente. Para apoyar la inferencia en el dominio de la entidad un mapeo debe satisfacer tres condiciones.

|Estado|Cuestión del examen|
|---|---|
|Anchoring|¿Qué eventos o mediciones de prueba independientes soportan este mapeo? ¿Qué diferenciaría si la explicación estuviera equivocada?|
|No circularidad|¿Pueden los terrenos permanecer independientemente? ¿Podemos todavía identificar las observaciones sin la explicación?|
|Timestamps|¿Cuándo ocurrió el fenómeno, cuándo se obtuvo la evidencia y cuándo se hizo juicio?|

Supongamos que alguien dice que un ángel guió la manzana caída. Las cuentas que compiten pueden citar la caída. Si el ángel se define únicamente por la caída y luego se utiliza para explicar ese mismo evento, carece de apoyo independiente. Una narrativa puede usar esta afirmación. Este único registro no puede sostenerlo en inferencia pública.

### 11.5 Validez y anidación de subconjuntos de Li

Los subconjuntos de Li organizan nodos por criterios declarados. Cada asignación necesita una dimensión, condiciones de membresía, una cadena de fenómenos y una versión. Rastrear qué asignaciones cambian con una categoría de padre.

La clasificación de superficies como roja requiere iluminación, mediciones y umbrales. Un resultado que los cambios bajo otra luz pueden exponer condiciones incompletas. Crear una nueva clase inmediatamente podría ocultar el problema de medición.

Flag falló las asignaciones y conclusiones dependientes. Si una condición de definición falla, revise el subconjunto pertinente. Retenga la estructura antigua para explicar por qué los juicios anteriores tuvieron o necesitaban corrección.

## 12. Componentes del hipergrafo

### 12.1 Símbolos y relaciones básicas

Identificar una manzana particular, la clase de manzanas y la clase de frutas por separado. Fijar la dimensión y la versión antes de leer la notación de ejemplo.

|Notación|Significado|Ejemplo|
|---|---|---|
|x ∈ S|Pertenencia a un subconjunto de Li|Muestra a ∈ Manzanas|
|S ⊆ T|Todo elemento de S pertenece a T|Manzanas ⊆ Frutas|
|T ⊃ S|T contiene estrictamente a S|Frutas ⊃ Manzanas|
|H(V, R)|La plantilla R conecta a los participantes V|A recoge la manzana a en el huerto B|

Desde la membresía de una en Manzanas e inclusión de Manzanas en Frutas, infiere que una pertenece a Frutas. Primero verifique que Apple pertenece a la misma clasificación en ambos usos. Una comida y una marca con el mismo nombre no pueden licenciar esta inferencia.

### 12.2 Nodos de entidad física

Cada nodo marca un objeto o evento identificable. Grabar su identificador, criterios de reconocimiento, intervalo de existencia, fuente de observación y versión ancla. Diferentes nombres pueden referirse a un objeto y un nombre a diferentes objetos. Verifique la identidad en ambas direcciones antes de fusionarse.

Una lista de notas pierde orden, intervalos y duración en una melodía. Use Flow para preservar el intervalo de proceso, las condiciones para la continuidad de la identidad y la secuencia original para su revisión.

### 12.3 Nodos de entidad teórica

Fenómenos, reglas, alcance y posibles falsificadores. Destinguir el primer nombre de una relación desde el momento que pudo haber sostenido. Una teoría posterior puede guiar una prueba retrospectiva.

### 12.4 Hiperedges y roles de participante

“Una manzana escogida a partir del árbol C en el huerto B” implica una persona, ubicación, árbol y fruta. Una visita al huerto, el árbol que da fruto y una tenencia de una manzana puede ser verdad de diferentes ocasiones.

Un hiperarista une roles en un solo evento. El intercambio de roles puede cambiar el significado manteniendo los nodos idénticos. Record HEID, participantes y roles, plantilla, tres vecestamps, ruta de anclaje, validez y versión.

|Campo|Ejemplo|
|---|---|
|Relación y funciones|Recogiendo. Agente A, ubicación B, árbol fuente C, objeto a.|
|Ventana del evento|09:00 a 09:01 en una fecha especificada con un reloj común.|
|Camino de prueba|Rastrea la misma manzana continuamente de rama a mano.|
|Invalidación|Una brecha de cámara permite la sustitución o localización, persona y tiempo no se puede alinear.|

Los anclajes perdidos, una plantilla inaplicable, conflictos de tiempo, motivos intrazables o una dependencia totalmente cerrada evitan el uso como relación establecida.

### 12.5 Plantillas de relacion

La capa metalógica especifica la conjunción, disyunción, negación e implicación. Las relaciones abstractas abarcan la membresía, inclusión, contacto, acción y dirección. Las plantillas de comportamiento concretos dan los papeles y pruebas necesarios para actos como la selección. Indica cómo se deriva una nueva plantilla y qué distingue las acciones cercanas.

### 12.6 Dimensiones ortogonales y anidadas

Clasifique una manzana por variedad, lote de cosecha y propiedad. El mismo objeto tiene criterios distintos en cada dimensión. La ortogonal significa por separado clasificable sin asumir la independencia estadística. La variedad no puede establecer la propiedad. Enlazarlos a través de pruebas como la venta y entrega.

## 13. Meta-mapadoras y reglas de generación

### 13.1 Once meta-mapadoras

Los meta-mapadores definen las operaciones de grafito elemental. Los candidatos generados deben pasar los cheques en 13.2 antes de reutilizar la inferencia.

|Símbolo|Operación|Comprobación|
|---|---|---|
|1|Conteo discreto|¿Podemos distinguir objetos y evitar contar doblemente?|
|∈|Miembros|¿El objeto cumple los criterios de esta versión?|
|Abst|Abstracción|¿Pueden rastrearse las características compartidas a ejemplos y probarse contra los contraexamples?|
|Flow|Proceso|¿Cuándo empieza y termina? ¿Qué estructura perdería la discretización?|
|∧|Conjunción|¿Pueden las afirmaciones mantenerse juntas bajo las mismas condiciones?|
|¬|Negación|¿La evidencia excluye el caso o simplemente no lo observamos?|
|→|Cartografía dirigida|¿Qué dirección y condiciones se aplican? La causación necesita pruebas independientes.|
|∨|Disjunción|¿Qué alternativas tienen o permanecen sin probar? ¿Pueden esperar varios?|
|=|Equivalencia o fusión|¿Los dos identificadores conducen al mismo objeto en el mismo dominio y tiempo?|
|Timestamp|Tiempo de unión|¿Se distingue la existencia, la observación y el juicio?|
|No circularidad|Verificación de la dependencia|¿Está cerrado el camino? ¿Hay un ancla independiente?|

Estas operaciones pertenecen a la versión actual. Si no pueden representar un objeto, inicie sesión el fallo, proponga una corrección y mantenga versiones bajo 9.3.

#### El alcance de la negación

“No se encontró bola roja en el área visible” reporta una búsqueda local. “No hay bola roja en la caja” excluye a uno en cualquier lugar dentro. Si un separador esconde la mitad de la caja, el primero puede ser cierto mientras que el segundo permanece indeterminado. La exclusión requiere cobertura del alcance pertinente.

### 13.2 Condiciones de generación válida

Eche un vistazo a este pedido en la construcción. Reutilizar los resultados mientras que válido y volver a comprobar las trayectorias afectadas cuando los locales, versiones o pruebas cambian.

|Paso|Medida|En el fracaso|
|---|---|---|
|1|Observaciones crudas separadas de Li extraída|Preserve observations without promoting them to laws.|
|2|Anclajes necesarios para comprobar|Lista objetos y pruebas perdidos.|
|3|Hora de comprobar|Las relaciones simultáneas necesitan un intervalo de superposición. Conflictos de bandera.|
|4|Verificar las dimensiones y la mediación|Retener a un candidato cuando ninguna cadena conecta los criterios.|
|5|Comprobación de circularidad|Marcar argumentos totalmente cerrados sin soporte independiente como lógicamente inválido.|
|6|Trazabilidad de comprobación|Confianza suspendida si no se pueden recuperar fuentes y versiones.|
|7|Buscad contraexampos|Reducir, revisar o retirar el mapeo si un contraejemplo sostiene.|

Considerar “Todas las revoluciones implican resistencia a la opresión”. Si la resistencia define las revoluciones seleccionadas, encontrarlas en todos los ejemplos simplemente repite la definición. Una prueba empírica necesita criterios de selección independientes y formas de identificar la opresión, respuesta y resistencia.

### 13.3 Generación a través de dimensiones

Una manzana es una clasificación biológica, el trabajador un papel social y la elección de una acción. Ver a alguien tomar fruto de un árbol y ponerlo en un contenedor vincula persona, objeto y acción. El empleo como recolector requiere evidencia de arreglos laborales o motivos equivalentes.

Una cadena mediadora de fenómenos apoya cada enlace adicional. La evidencia de una capa no puede llenar automáticamente una brecha en la siguiente.

### 13.4 Generación de los primeros principios

Cuando las clases y cartografías existentes no representan un fenómeno, VE obtiene una nueva explicación candidata del propio fenómeno.

Grabar una cadena verificable independiente, extraer una explicación y especificar sus límites. Pruébalo contra la cadena, comprobando autodependencia y compatibilidad del tiempo. Coloca los tres sellos y crea anclajes y estructuras gráficas después de la validación.

Para las relaciones derivadas de Li validada, lista local, reglas y pasos. Una derivación puede proponer una observación. La compatibilidad con los conocimientos existentes por sí sola no puede establecer que se haya hecho la observación.

### 13.5 Anchoring gaps and suspension

La información más útil en una evaluación incompleta es qué probar después.

|Punto de parada|Falta de elemento|Cuándo volver a entrar|
|---|---|---|
|Anclaje fallido|Criterios que distinguen el objeto o la relación|Nuevo material de identificación o método.|
|Prueba de existencia incompleta|Evidencia estableciendo o excluyendo la existencia|Cobertura más amplia, eliminación de obstrucción o registros independientes.|
|Falta de observación|Insufficient evidence and no checkable derivation|Especifique un tiempo y método de observación.|
|Suspensión del juicio|Derivación verificable en espera de observación|Ventana de observación, locales revisados o contraejemplo.|

Todas las filas son indeterminadas y las razones pueden superponerse. Para la suspensión, reporte la derivación, alcance, evidencia independiente, posibles contraexamples y observaciones necesarias. Sin un modelo de probabilidad calibrada “sólo” no se puede convertir a un número.

Una conclusión derivada condicionalmente de una reclamación suspendida debe mantener esa calificación. Prueba caminos independientes por separado. Una brecha en una rama no necesita invalidar cada rama.

### 13.6 Cuándo formar un nuevo subconjunto de Li

Compruebe la identidad y el método de la muestra antes de decidir si una vieja definición es demasiado estrecha, la evidencia es incompleta o una nueva categoría es necesaria.

Supongamos que una clasificación requiere el nacimiento vivo de todos los mamíferos. El platilpo desafía esta condición. Retener su estado mamífero requiere revisar la exclusión de las capas de huevo. Los monotremes se pueden colocar dentro de los mamíferos. Ponerlos junto a los mamíferos al mismo nivel contradiría esa membresía.

#### Seis condiciones

Comprueba que el objeto está anclado y las clases existentes no expresan una distinción relevante. Verifique que las nuevas características pueden ser probadas independientemente y la definición no es circular. Tiempos y versiones completos, a continuación, especificar las condiciones para la reducción, fusión y revisión. Un cambio de nombre solo no puede crear una clase.

#### Presentación y examen

Incluya la definición anterior, contraexample, criterios propuestos, miembros afectados y anclas. Completo cheques preliminares y tiempo de atar antes de admitir un candidato. El reconocimiento por un nodo independiente indica recibo sin acuerdo.

|Condición|Acción|
|---|---|
|Sin acuse de recibo independiente en 30 días|Mantener pendiente, sin activación.|
|Primer acuse independiente|Abrir otro plazo de 30 días para la revisión.|
|Revisión independiente favorable|Marcar como revisado y publicar el procedimiento y su alcance.|
|Vence el plazo sin contraejemplo válido ni revisión favorable|Permitir el uso provisional hasta una revisión activa.|
|Contraejemplo válido en cualquier momento|Suspender los usos afectados, publicar el contraejemplo y devolver para corrección.|

Ambos caminos pueden funcionar juntos. El uso provisional nunca confiere automáticamente el estado revisado. Las versiones revisadas permanecen abiertas a contraexamples. El uso de pruebas es una regla de colaboración. Las pruebas determinan las reclamaciones individuales. Mantenga las versiones, las objeciones y los motivos abiertos a la inspección independiente.

## 14. Conocimientos distribuidos

### 14.1 Emergencia

Dos nodos independientes estudian las mismas manzanas. Un registro de variedad y maduración, otro transporte y daño. Una vez que sus lotes, los tiempos y los identificadores coinciden, pueden preguntar cómo la madurez se relaciona con las pérdidas sin haber diseñado un gráfico completo por adelantado.

VE llama a esta formación de estructuras compartidas desde el surgimiento de operaciones locales. Los ganglios comparten reglas iniciales para el mapeo, generación, primeros principios, clasificación, circularidad y tiempo. Si esto produce estructuras estables y útiles requiere pruebas.

### 14.2 Asientos de raíz y VEAI

Los nodos VEAI observan, proponen, prueban y mantienen versiones locales. Un nodo raíz recibe, agrega, compila y distribuye registros y respuestas consultas. No tiene autoridad especial para decidir los hechos por otros. Los ganglios pueden trabajar fuera de línea y comparar las diferencias después de la reconexión.

### 14.3 Mesas redondas y bases de datos externas

Los nodos pueden convocar una mesa redonda temporal para conciliar las definiciones o examinar el desacuerdo. Intercambia caminos y repite las pruebas. Recordar las condiciones de acuerdo o retener ambos resultados y el primer punto de divergencia.

Mantenga imágenes, registros, archivos y lecturas de sensores en bases de datos externas. Los ganglios pueden extraer cadenas candidatas. La colección por sí sola no puede calificar la materia prima como ancla.

### 14.4 Aggregation, compilation and distribution

Los destinatarios pueden disminuir las actualizaciones incrementales, aplazarlas o mantener los tenedores. Compare manifiestos, reglas de compilación y versiones de distribución cuando los espejos discrepan. Apéndice las correcciones mientras se conservan las actas controvertidas. Guardia independiente de espejo, verificación y reemplazo contra una sola autoridad.

## 15. Construcción, integración y límites

### 15.1 Prioridades de aplicación

Construya primero un procedimiento independiente. Con pequeños conjuntos de pruebas, ¿podemos reproducir un resultado, localizar el apoyo perdido después de eliminar evidencia clave y corregir un juicio preservando al mismo tiempo su historia cuando llega un contraejemplo?

Almacene proposiciones originales, átomos, anclas y juicios sucesivos por separado. Los repositorios compartidos, los hipergrafos y la cooperación entre los nodos llegan más tarde. Una vez que el proceso es verificable, los modelos de lenguaje pueden sugerir clasificaciones y enlaces a través de dimensiones.

### 15.2 Integración con modelos de lenguaje grande

|Layer|Responsabilidad|Prueba|
|---|---|---|
|Selección de productos|Afirmaciones fácticas separadas, hipótesis y desconocidos.|¿La oclusión se convierte en “individuo” en “absentimiento”?|
|Cooperación neurosímboca|El modelo sugiere candidatos. Un procedimiento simbólico traza locales, anclas y versiones.|¿Puede la eliminación de pruebas cruciales restaurar un veredicto indeterminado?|
|Representaciones vectoriales|Explore representaciones de nodos, hiperaristas y versiones para modelos.|¿ persiste un modelo en citar un hallazgo supersed?|

Estas propuestas pueden ser probadas por separado. Retirar o corregir falsas afirmaciones fácticas. Los desconocidos pueden aparecer como preguntas calificadas o hipótesis. El calificar una propuesta falsa para la discusión difiere de afirmarla.

### 15.3 Límites del sistema

Límites relativos a cosas físicas. El gráfico conserva Li ya extraída. La cobertura más amplia no puede establecer un conocimiento exhaustivo de Wu.

Autoevaluación. ¿Qué afirma «VE es verdadero»? Si la única razón es que VE se declara verdadero, la conclusión ya sirve de premisa. La autorreferencia no siempre produce una paradoja, pero un círculo sin anclaje independiente no puede justificarse a sí mismo.

Si se afirma que todo veredicto definido de VE es correcto para cualquier proposición aplicable, la afirmación es universal. La comprobación caso por caso exigiría agotar los casos. Basta un error verificado de forma independiente bajo las condiciones previstas para refutarla. Una prueba general exigiría un sistema formal, hipótesis y un criterio de corrección. Aquí no se ofrece tal prueba.

Conviene distinguir exactitud y cobertura. Un procedimiento que siempre contesta «indeterminado» podría evitar cualquier fallo sin resultar útil. Hay que informar del número de juicios correctos, incorrectos e indeterminados y de sus motivos.

Límites del acceso de primera persona. AI puede reconocer informes de experiencia y probar hechos públicos asociados. “Estoy sufriendo” no puede darle la perspectiva de primera persona del orador.

> La evaluación puede concluir mientras continúa la investigación de su objeto.

## Apéndice A. Fórmulas y condiciones de ejecución

### A.1 Identidad en el anclaje

> Porque A, por lo tanto A. / A, porque A. / A, por lo tanto A.

La primera A inicia la identificación. El segundo denota lo que una identificación exitosa devuelve. La operación falla sin un referente. Leer esto como prueba de la proposición A por A llevaría a la circularidad discutida en 4.3.

“A es lo que A es” también significa que las características usadas para identificar un objeto en una ocasión no lo agotan.

### A.2 La fórmula de anclaje

`True(P,R,Te) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te)]`

P es una afirmación desambiguada, R el dominio y E el objeto o configuración identificado bajo todas sus condiciones. Te, To y Tj abbreviate T_exist , T_observe y T_judge . Mantenga el referente fijado a lo largo de un juicio.

### A.3 Verdad observada

`True_obs(P,R,Te,To) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te) ∧ Witnessed(E,R,Te,To)]`

La observación debe ajustarse a los requisitos de objeto, tiempo y prueba. La mera existencia de un registro de observación no puede garantizar esto.

### A.4 No circularidad

`True_obs(P,R,Te,To) ⇒ ¬Closed(Dep(P),R,Te)`

Dep(P) denota los fundamentos del juicio. Cerrado se refiere a las dependencias necesarias que permanecen completamente cerradas sin un ancla independiente eficaz después de los cheques externos. Revise los anclajes cuando aparezca un ciclo. La ausencia de ciclos por sí sola no puede establecer la verdad.

### A.5 Mesa de la decisión

Distinguir “el objeto no existe” de “no podemos establecer si existe”. El primero es un hallazgo negativo, el segundo un estado de evidencia. Registre la evidencia antes de aplicar la tabla.

Después de las comprobaciones preliminares y de acceso, la identificación récord K, el apoyo suficiente S y los motivos suficientes para la exclusión D para la misma lectura. Tanto el apoyo como la exclusión deben abarcar el alcance y el tiempo de destino y cumplir los criterios de observación del dominio. No significa que el cheque no haya encontrado motivos suficientes.

|K|S|D|Veredicto|Razón o acción|
|---|---|---|---|---|
|Fallo|—|—|Indeterminado|Explique por qué el anclaje falló.|
|Éxito|Sí|No|Verdadero|Indicar las pruebas a favor.|
|Éxito|No|Sí|Falso|Dar el camino de exclusión.|
|Éxito|No|No|Indeterminado|Indicar las lagunas. Suspender el juicio si se aplica el apartado 13.5.|
|Éxito|Sí|Sí|Indeterminado|Registros conflictivos. Revise la identidad, el tiempo, el método y la versión.|

Los elementos no comprobados esperan la revisión y no pueden predeterminarse a No. Marcar un argumento circular totalmente sin soporte como lógicamente inválido y buscar motivos independientes. Informe indeterminado si no hay camino disponible o falta acceso de primera persona. Marcar una prueba de atributo saltado porque su premisa fue excluida como inaplicable.

### A.6 Versión de repositorio

`Version(E, n + 1) = Version(E, n) + 1`

n cuenta los apéndices completados en una serie. Retenga las marcas originales. Forks requieren identificadores de nodos y versiones para padres. La coincidencia de enteros por sí sola no puede establecer identidad a través de los nodos.

### A.7 Cadenas requeridas para entidades teóricas

`Admitted(E,R_E,Te) ⇒ PhenomenonChain(E,Te)`

Esto se aplica a las entidades teóricas. Los medios admitidos son elegibles para inferencia en el dominio de la entidad. Es necesaria una cadena de fenómenos. También deben pasar las otras revisiones de generación y evaluación.

### A.8 Hora

`True(P,R,t1) ⇏ True(P,R,t2)    [t1 ≠ t2]`

La verdad en un momento por sí sola no puede establecer la verdad en otro. Las pruebas que abarcan un intervalo pueden apoyar juicios dentro de él si se declaran los motivos para la cobertura.

### A.9 Separación del dominio

R_E , R_S y R_O denotar la entidad, dominios simbólicos y observacionales. P_E , P_S y P_O denota las lecturas de una expresión en cada uno.

`True(P_E,R_E,Te) ⇏ True(P_S,R_S,Te)`

`True(P_S,R_S,Te) ⇏ True(P_O,R_O,Te)`

`True(P_O,R_O,Te) ⇏ True(P_E,R_E,Te)`

La verdad en un dominio no puede por sí misma conferir la verdad en otro. Explique cómo la evidencia de dominio cruzado conecta un registro fuente a una afirmación de destino y probarlo en el dominio de destino.

### A.10 Generar una entidad de proceso

`Flow(σ) → ProcessNode(σ)`

σ denota un proceso de observación pública extendido en el tiempo. Usar un nodo de proceso cuando los nodos aislados pierden relaciones temporales esenciales. Intervalo récord, método, criterios de reconocimiento y cadena de fenómenos. Revise la circularidad. La flecha aquí denota generación.

#### Notación y alcance

⇔ indica equivalencia, ⇒ implicación, ⇏ que la izquierda por sí sola no implica la derecha, ¬ negación, ∧ conjunción y ∃ cuantificación existencial. Especifique las flechas de cada plantilla. Distinga orden temporal, dependencia probatoria e implicación.

## Apéndice B Términos clave

### B.1 Juicio y dominios

|Término|Significado en VE|
|---|---|
|Valor de la verdad|Ya sea que una aserción ostenta por su referente, dominio y tiempo.|
|Verdad metafísica|La condición en el axioma, independiente de un juez particular que obtenga pruebas.|
|Verdad observada|La verdad reportable después de anclaje, existencia y controles de observación en el dominio pertinente.|
|Posiblemente invariante|Una verdadera proposición puede seguir manteniendo dentro de su alcance teórico.|
|Dominio de las entidades|Wu y Li. Las entidades físicas y teóricas son públicamente testables.|
|Dominio simbólico|Signos, instituciones, reglas formales y narrativas dentro de un sistema especificado.|
|Dominio de la experiencia vivida|Experiencia dada directamente a su tema.|
|Dominio de lo real|Lo que queda inagotable por los juicios en los tres dominios.|
|Anchoring|Identificar un objeto o relación por criterios explícitos y un camino trazable.|
|Prueba de existencia|Comprobando si un objeto o relación identificado obtiene en el intervalo de destino.|
|Cadena de fenómenos|Eventos, mediciones y enlaces verificables independientes que fundan una entidad teórica.|
|Anclaje externo|Un registro independiente válido que apoye la premisa pertinente fuera del bucle.|
|Suspensión del juicio|Una razón para un veredicto indeterminado. Una predicción verificable espera observación.|
|Tres veces mástil|Tiempos de existencia, observación y juicio.|

### B.2 Límites terminológicos

La observación describe cómo se obtiene la evidencia. El dominio observacional restringe quién puede confirmar la experiencia. Un dominio determina los criterios de prueba. Una dimensión típicamente clasifica dentro del gráfico. Múltiples clasificaciones de una manzana no añaden dominios.

### B.3 Wu, Li y generación

|Término|Significado en VE|
|---|---|
|Wu|El conjunto de todas las entidades físicas, incluidos los observadores y sus instrumentos.|
|Li|El conjunto de todas las entidades teóricas, sin incluir las construcciones puramente simbólicas.|
|Validated Li|Li con una cadena verificable de fenómenos que satisfacen las limitaciones aplicables.|
|Construcción puramente simbólica|Un constructo que sostiene sólo en un sistema de símbolos, sin la correspondiente cadena física de fenómenos.|
|Subconjunto de Li|Una colección organizada por una dimensión y criterios de afiliación.|
|Node|Un identificador de entidad en el gráfico. Los nodos de proceso conservan la duración.|
|Hyperedge|Una estructura que une a los participantes en una relación por función.|
|Plantilla de traducción|Reglas para tipo, roles, dirección, condiciones y pruebas.|
|Meta-mapper|Una operación que genere o limite estructuras gráficas bajo 13.1.|
|Cadena mediadora|Fenomena apoya independientemente un enlace interdimensional.|

### B.4 Almacenamiento y colaboración

|Término|Significado en VE|
|---|---|
|Repositorio de verdad|Entidades y anclajes de relación versionados en la entidad y dominios simbólicos.|
|Hipergrafo de verdad|Una estructura extensible de cartografías Wu-Li, membresía e hiperaristas limitada por el anclaje.|
|VEAI node|Un nodo de computación local independiente con reglas de evaluación y generación.|
|Root node|Un nodo compartido recibiendo, agregando, compilando y distribuyendo registros.|
|Mesa redonda|Un protocolo temporal para el intercambio de caminos, revisión independiente y marcadas diferencias.|
|Emergencia|La generación local bajo reglas iniciales compartidas produce gradualmente cartografías más grandes.|
|Ajuste de la versión|Comparación de versiones y fuentes a través de nodos con diferencias rastreables retenidas.|

## Apéndice C Procedimiento rápido

### C.1 De la sentencia a la presentación de informes

|Paso|Medida|Si las condiciones fallan|
|---|---|---|
|1 Registro|Guardar texto, fuente, tiempo de destino y contexto.|Lista lecturas alternativas de referencias ambiguas.|
|2 Precheck|Trace dependencias y ciclos de comprobación para anclajes externos.|Marcar un argumento totalmente cerrado sin motivos independientes lógicamente inválidos.|
|3 Decompose|Preserve quantifiers, negation and necessary premises when identifying atoms.|Devuelve nuevas dependencias para prever.|
|4 Identificar|Establecer dominio, acceso, objeto, relación y roles.|Respetar los límites de primera persona. Prueba nuevos anclas después de que te eche un vistazo.|
|5 Existencia|Comprobar cobertura y evidencia en el momento de destino.|Explicar cualquier prueba de existencia incompleta.|
|6 Observaciones|Aplicar A.5 para apoyar y excluir. Vuelva a ser verdadero, falso o indeterminado.|Lista de conflictos y predicciones del pabellón en espera de la observación bajo 13.5.|
|7 Report|Listar resultados por dominio con terrenos, versiones y trayectorias de revisión.|Nunca rellene una brecha usando el veredicto de otro dominio.|

### C.2 Ejercicio de examen

“A las nueve había una bola roja en la caja A.” Una fotografía a través de un agujero en nueve muestra la mitad delantera sin una pelota roja. Una vista completa en cinco últimos nueve no muestra ninguna bola roja.

La primera vista pierde parte de la caja. El segundo no puede resolver su contenido cinco minutos antes. Sin pruebas que descartan cambios entrelazados el resultado de nueve sigue siendo indeterminado porque la prueba de existencia es incompleta.

Si otra vista sincronizada en nueve muestra una bola roja detrás del divider, anexa un nuevo juicio. Preserve the old report so reviewers can see why the conclusion changed.

## Autoría y derechos de autor

### Origen y declaración del autor

P. Wang propuso los axiomas, el procedimiento y la arquitectura de VE. El autor utilizó modelos AI para examinar argumentos y refinar la estructura. AI ayudó a editar, reescribir y traducir. El texto simplificado chino rige todas las traducciones.

El autor reconoce la influencia de los tres registros de Lacan. Los cuatro dominios y criterios utilizados aquí siguen las definiciones en este documento.

El capítulo 3 localiza las preguntas en estudio. Ejemplos hipotéticos ilustran las pruebas de procedimiento y no constituyen hallazgos empíricos independientes.

### Registro de la versión

Autor · P. Wang.

Revisado del manuscrito chino 1.0.4.

Whitepaper 1.1.0 · 2026-12-15

Proyecto · https://github.com/PingWang-1984/ve-whitepaper

### Derechos de autor y permisos

© 2026 P. Wang. Algunos derechos reservados. Rigen las condiciones de los acuerdos correspondientes al texto.

Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) permite copiar, compartir y adaptar, incluido el uso comercial, sujeto a sus términos.

Licencia https://creativecommons.org/licenses/by-sa/4.0/

Para investigación, enseñanza y publicación, consulte [Academic-Use-Agreement.md](../Academic-Use-Agreement.md). Para usos fuera de la licencia general, consulte [COMMERCIAL.md](../COMMERCIAL.md) y contacte con el autor.

Debate · https://github.com/PingWang-1984/ve-whitepaper/issues

Contacto · 198914151+PingWang-1984@users.noreply.github.com
