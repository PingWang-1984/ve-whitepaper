# VE · La verdad de un enunciado

Veritas Enuntiationis · P. Wang · v1.1.1 · 2026-12-17 · Source 1.0.4

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

## Resumen · Traducción automática, prevalece el original chino

Mainstream modelos de lenguaje grande generan el texto probabilísticamente. Pueden calcular qué símbolo es más probable que llegue después, sin embargo, carece de una manera de “conocer” si una propuesta es verdadera. Esto hace que la alucinación de AI sea un problema estructural. A medida que el costo de generar texto se aproxima a cero, las narrativas falsas proliferan exponencialmente. Más allá de la sobrecarga de información, el riesgo es que la verdad se diluye, obsesiona e imposible de identificar.

Las respuestas actuales, incluida la generación aumentada de recuperación, las herramientas de verificación de hechos y la lógica formal, funcionan a nivel de probabilidades o símbolos. Dejan abierta una pregunta fundamental. ¿Qué significa que una propuesta sea verdadera?

VE (Veritas Enuntiationis, The Truth of an Utterance) propone un procedimiento que cualquiera pueda realizar. Una proposición califica como verdad presenciada si y sólo si, en el dominio y el plazo especificados, está anclada a una entidad que existe y se ha observado. VE pasa de la consistencia interna dentro de un sistema simbólico a probar este ancla. El marco introduce cuatro dominios, un axioma anticircularidad, timetamps y control de versiones.

Los dominios de la Entidad, de lo Simbólico y de la Observación se evalúan por separado. Los resultados no se fusionan. El dominio de lo Real designa lo que queda sin agotar tras estas evaluaciones.

La arquitectura propuesta tiene dos partes. El repositorio de la verdad almacena anclas para entidades y relaciones, sus historias de versión y horarios. La verdad hipergraph mapea fenómenos físicos a entidades teóricas, los vincula a través de hiperedges y utiliza meta-mappers para generar nuevas estructuras. Juntos apoyarían los nodos VEAI distribuidos y proporcionarían sistemas de IA un modelo mundial revisible y una interfaz para evaluar las reclamaciones.

VE es un marco metalógico abierto. Cualquier parte independiente puede repetir y comprobar un juicio. Su valor reside en esa testabilidad y en su potencial para apoyar la infraestructura cognitiva compartida a través del repositorio de la verdad y el hipergrama de la verdad.

Palabras clave — evaluación de la verdad, anclaje ontológico, separación del dominio, axioma anticircularidad, repositorio de la verdad, hipergrafía de la verdad, alucinaciones AI, marco metalógico

## 1. ¿Por qué importa la verdad?

### 1.1 La vulnerabilidad estructural de la cognición humana

La forma en que los seres humanos obtienen acceso se obtiene principalmente indirectamente a través del lenguaje, la cultura, la educación y las estructuras narrativas bien estructuradas. La verdad testimoniada es el resultado de una determinación que los intelectuales han sido nombrados a través de un sistema de símbolos y han completado el anclaje y la prueba en el dominio Entity. La verdad testimoniada no es eterna, sino abierta a "posiblemente constante": es real en la ventana actual del tiempo y puede ser verdadera en el pasado, ahora y en el futuro, pero tiene que ser confirmada por verificación en tiempo real. "Posiblemente constante" significa un fenómeno que se observa ahora en el dominio de la Entidad y ha sido determinado a ser real en la ventana actual del tiempo, y cuyo valor verdadero puede continuar con el tiempo y no absolutamente confirmado.

Tomemos como ejemplo el acto social de “matrimonio”. En un entorno cultural, hay una conciencia general entre los ancianos de que “las personas deben casarse. Cuando se les pide por razones, a menudo son incapaces de dar una respuesta basada en pruebas. Acaban de decir: "Todo el mundo se va a casar. Esta no es la conclusión de su examen de primera mano, pero en el momento en que acceden al sistema lingüístico, la recepción continua de infiltración en su propia estructura mental sin el lenguaje de anclaje. En la mayoría de los casos, es imposible para la mayoría de las personas distinguir entre “esta es mi propia conclusión” y “la idea de que alguien me ha inculcado”. No pueden distinguir entre “creo” y “es verdad”. Porque creo en una religión, sea verdadera o no, y es verdad. Es una verdad testada de testigos.

El sistema cognitivo humano, desde el punto de vista del fenómeno, muestra una tendencia a aceptar información desde dominio simbólico y carece de mecanismos para probar dominio de Entidad. Las razones de esto pueden ser variadas, y es precisamente el resultado de esta causa estructural que se presentó VE.

Por ejemplo, una persona puede creer que “un hombre debe casarse” y vivir en él, pero si la proposición de que “una persona debe casarse” nunca se ha probado si el anacronamiento se realiza o no en el dominio de la Entidad. Puede que haya pasado toda su vida corriendo una premisa sin pruebas, y su estructura cognitiva nunca se ha detectado: aún no ha sido probada.

Este fenómeno está generalizado en todos los niveles del sistema cognitivo humano, desde la opinión política y el juicio moral hasta los sistemas de elección y creencias profesionales. Todo el mundo opera en cierta medida sin ser probado y los considera como “su propio juicio”, mientras que de hecho están impregnados por un símbolo que cubre la estructura cognitiva del dominio simbólico.

Así pues, la vulnerabilidad estructural de la conciencia humana radica ahora en la falta de capacidad para poner a prueba el tema en un dominio de Entidades y juzgar si cumple con el estándar de verdad revisado.

### 1.2 Alucinación de la AI como acelerador

Las alucinaciones como fenómeno son nuevas. Pero su núcleo es una antigua vulnerabilidad estructural y se ha amplificado a un ritmo exponencial en la era AI.

En 1.1, describimos la vulnerabilidad estructural de la conciencia humana: una persona puede pasar su vida dirigiendo una premisa no comprobada sin ser consciente de su fuente. Esta vulnerabilidad se está extendiendo lentamente en las sociedades tradicionales. Una costumbre o un conjunto de conceptos pueden tomar décadas para penetrar el tejido cognitivo de una generación. La velocidad a la que emerge y transmite la información limita la velocidad a la que el valor de la verdad colapsa.

Ha subido Ai, ha cambiado todo esto.

El texto producido por el modelo de lenguaje grande no se basa en conclusiones basadas en pruebas genuinas, sino que se basa en una proyección de símbolos de la distribución estadística. No tiene sentido, ningún cuerpo, ninguna habilidad para probar la presencia en el dominio Entity. Sólo puede predecir el próximo símbolo más probable dentro del dominio simbólico, basado en la frecuencia actual del texto existente. Nada en el dominio simbólico humano, y el dominio simbólico en sí mismo contiene un gran número de proposición y entidades no comprobadas e indiferenciadas. AI sólo los estaba repitiendo, no probando.

Esto da un carácter único al texto producido por AI: puede producir una declaración que parece completamente cómoda sin ninguna terminación de anclaje. Puede escribir toda una opinio juris sobre el concepto de “matrimonio” sin saber exactamente a qué tipo de relaciones sociales y biológicas este concepto corresponde en el dominio Entity. Puede empaquetar una proposición no comprobada como una conclusión “posiblemente verdadera” sin haber probado ningún local y salida con muy alta fluidez y confianza.

Por lo tanto, el efecto real de la ilusión de AI no es crear un "falso", sino acelerar la dilución del valor de la verdad. Antes de intervenir AI, un individuo necesita recibir un gran número de condiciones previas no comprobadas a través del sistema lingüístico durante décadas antes de que su estructura cognitiva esté cubierta por dominio simbólico. Ahora, AI puede generar decenas de miles de palabras de texto autoconformado en unos minutos. Cada uno se ve real y cada parte fluye lógicamente sin saber si debe completar el anclaje en el dominio Entity. Funciona en el dominio simbólico, pero está suspendido en el dominio Entity.

Estos textos, dentro del dominio simbólico son perfectos. Son internamente coherentes, estructuradas y de acuerdo con todas las reglas del sistema lingüístico. Pero no apuntan a ninguna entidad real. Son ondas de ciclismo en el océano simbólico, no árboles que crecen en la Tierra.

Cuando una persona recibe tales textos en gran número, su estructura cognitiva entra en un estado extraño: recibe mucha información pero no obtiene ningún anclaje. Su cantidad de información ha aumentado, pero su densidad de valor de la verdad ha disminuido. La densidad del valor de la verdad, que se refiere a la proporción de reclamaciones en información que han completado pruebas de anclaje, es un indicador del porcentaje de la verdad presenciada en las estructuras cognitivas. No sabía lo que era verdad, pero sentía que “muchas cosas se estaban presentando como verdaderas”.

La ilusión de AI no es un mal funcionamiento técnico, es la ampliación de velocidad del mecanismo de entrega de verdad de la estructura existente. Tradicionalmente, el colapso de la verdad tomó décadas para infiltrarse en una generación de estructuras cognitivas; y las ilusiones de IA, con sólo una interacción, unos segundos, pueden crear narraciones en dominio simbólico que no son formalmente distinguibles de la realidad.

Así, la esencia de las ilusiones AI no es que la IA “falsa”. AI no tiene capacidad para mentir. Es sólo dar una respuesta real sin anclaje. El problema no radica en la respuesta de AI, sino más bien en la incapacidad del receptor para probar el tema en el dominio de la Entidad y determinarlo como una verdad testimoniada. Aquí es donde Ve interviene.

### 1.3 El colapso de la verdad se extiende más allá de la tecnología

Las alucinaciones de AI son el caso más visible de una verdad fallida, pero está lejos de ser única. El colapso del valor de la verdad se ha producido simultáneamente en varios campos -en producción académica, en narrativas políticas, en percepciones personales y en el funcionamiento del sistema.

En la producción académica, el colapso del valor de la verdad es que la “credibilidad” de un papel ya no depende de si su afirmación ha sido hecha en el dominio de la Entidad por anacronismo como la Verdad Anudada, sino más bien de si se ha publicado en revistas creíbles y citado en suficientes documentos de seguimiento. Un sistema de ficción completamente autoconformado que cumple con las normas académicas en dominio simbólico puede ser distribuido como “conocimiento efectivo” en el mundo académico. Ya no es una pregunta necesaria si la afirmación básica del papel se hizo en el dominio Entity anclando como una verdad ingeniosa.

En las narrativas políticas, el colapso del valor de la verdad es que la eficacia de un conjunto de narraciones políticas ya no depende de su consistencia con hechos verificables, sino más bien de su capacidad para mantener su propia coherencia interna y movilizar suficiente identidad emocional. Los políticos pueden construir un conjunto coherente de narrativas lógicas basadas en las cuales se desarrollan políticas y se movilizan personas sin ninguna entidad real.

En el conocimiento personal, el colapso del valor de la verdad se manifiesta en la incapacidad de una persona para distinguir entre “Creo” y “es verdad”. Puede que haya estado dirigiendo un gran número de locales sin probar a lo largo de su vida, pero nunca ha sido consciente de su fuente. Su cantidad total de información ha aumentado, pero su densidad de Verdad Testigos ha disminuido - es decir, la proporción de información que recibió que había completado el anclaje y se consideró que había disminuido. La mayor parte de la información con la que entró en contacto fue en dominio simbólico, pero no en el dominio Entity, o probada como verdad magra.

En el funcionamiento del sistema, el colapso del valor de la verdad se manifiesta en el hecho de que la eficacia de la información que fluye dentro del sistema depende de si apoya la autosostenibilidad del sistema en lugar de si es real. El sistema puede basarse en un conjunto de narrativas no comprobadas para la formulación de políticas, asignación de recursos y adopción de decisiones, mientras que todo el sistema puede funcionar sobre la base del propio acuerdo de dominio simbólico, en lugar de en la realización de dominios de Entidad.

La característica común de estas áreas es que están reemplazando las palabras “Entity doing business” con las palabras “Symbolic domain’s own accord” como un estándar para el valor de la verdad. No mienten deliberadamente, sino que permiten que el sistema de símbolos se distribuya sin establecer nunca un “mecanismo de prueba de valor real”.

El “punto clave” de la ilusión de AI no es que crea una nueva forma de colapso de la verdad, sino porque sirve como acelerador para la vulnerabilidad cognitiva de las estructuras que se han acumulado a lo largo de miles de años a un ritmo exponencial en pocos años. No es la fuente del problema, es el prisma de lo que finalmente se vio.

El colapso del valor de la verdad es universal, y la ilusión técnica AI es sólo su entidad observable más visible a gran escala — esa parte del proceso de determinación VE que puede ser examinado, probado y exportado como una Verdad o falso Testigo.

## 2. Cuando fallan las herramientas existentes

### 2.1 El alcance limitado de la verificación de hechos

La premisa operacional de la verificación de hechos es que una declaración puede desglosarse en varios hechos atómicos discretos y verificables. Supone que el mundo está formado por unidades de valor de verdad aisladas, como ladrillos diseminados sobre la tierra, y que una prueba de bloque por bloque confirmará si todo el edificio es sólido o no.

Esta hipótesis se ha colapsado en la generación de AI. Una narrativa falsa generada por AI a menudo no está compuesta de hechos falsos individuales. Es un sistema completo de miles de declaraciones mutuamente solidarias, lógicas y autoconformes. Usted puede comprobar cada uno de estos átomos uno por uno, y pueden ser “real” — en el interior de la ficción, están diseñados para probarse mutuamente. Pero cuando pones todos los hechos juntos, lo que obtienes sigue siendo un mundo de ficción que no tiene nada que ver con él.

La verificación objetiva es parcial. Sólo significa “estos datos son falsos”, “Esta referencia no existe”, pero no puede penetrar una narrativa falsa completa, autoconformante y bien estructurada. Cuando una fuente ficticia es inyectada en suficientes “hechos reales” que pueden ser verificados independientemente por hecho, la verificación de hechos se convierte en un cómplice de narrativas falsas — proporciona una legitimidad parcial para este mundo ficticio.

La verificación factual es un microscopio. Pero la narrativa falsa es un bosque entero. Miras cada hoja con un microscopio, y nunca ves el bosque ardiendo.

Es por eso que no pudo completar el paso requerido por el VE: no fue “la consistencia de los hechos y registros individuales del átomo” sino “si la proposición misma existe en el dominio Entity, si hay una entidad física, si es la entidad natural, ya sea o no hay clain de fenómenos, y, si no hay un dominio Entity, al cual el título pertenece. ”

### 2.2 Anclaje superficial en RAG y búsqueda

RAG ' s lógica es permitir que los modelos busquen datos externos antes de generarlos, utilizando los resultados como el contexto en el que se generan. Suena como anclaje -- los modelos ya no se crean en un vacío, pero son recuperados de "datos reales".

Pero "La búsqueda" no significa "valor de verdad". El motor de búsqueda se ordena según la relevancia, no según el valor verdadero - no distingue entre "mejor razonable dominio simbólico autoconforming" y "verdad atestiguada que ya está en existencia en el dominio de la Entidad". Si el modelo tiende a producir una visión falsa, RAG encontrará para él elementos que apoyan esta idea falsa, que ya existen en Internet y son igualmente falsos. En otras palabras, en lugar de interceptar ilusiones, RAG puede proporcionar “evidencia” para alucinaciones.

Más letalmente, RAG sólo puede manejar la combinación de nivel de símbolo. Se redujo la palabra "real" a "similar".El modelo encuentra un texto de una base de datos externa que es el más similar a lo que se genera, y luego lo produce con confianza. Pero nunca respondió una pregunta más fundamental: ¿es el texto mismo, anclando en cualquier entidad real?

La búsqueda aumenta el sentido de seguridad para nosotros, no el valor de la verdad, sino la apariencia del anclaje. No resuelve las alucinaciones, sino que proporciona mejores disfraces para ellos.

### 2.3 ¿Por qué la lógica formal deja abierta la cuestión de la verdad

La lógica de la forma es una disciplina estricta, pero nunca trata del valor de la verdad. Se refiere a la validez del razonamiento.

Un razonamiento lógicamente perfecto cuya conclusión depende enteramente de la premisa del valor de la verdad. Logic te dice que si tu premisa es verdadera, entonces tu conclusión debe ser verdadera. Incluso puede decirle cómo en cuál de los pasos del razonamiento surgió la falacia. Pero no puede decirle si su premisa está anclando en una entidad real.

Este es exactamente el límite de la lógica de forma: opera dentro de un sistema de símbolos y no tiene ninguna interfaz con la existencia misma. Puede probar si el camino de empuje está cerrado, pero no si la premisa misma es verdadera.

Podemos construir un sistema que sea lógicamente completamente autoconciliado, y todos sus pasos de razonamiento son perfectos, pero lo que describe como el mundo no tiene nada que ver con él. Es un mundo falso que puede ser justificado como "eficaz" por la lógica de la forma. La lógica de la forma es un mapa de razonamiento, pero nunca te dice si la tierra bajo tus pies es real.

Para ver un ejemplo específico:

Premise 1: Todos los organismos que comienzan con "A" son aves.

Premise 2: Big Panda es una criatura que comienza con “A”.

Conclusión: El panda grande es un pájaro.

Dentro de la lógica formal, este razonamiento es válido, porque su estructura es la siguiente: todas las Ps son Q; Ss pertenecen a Ps; y por lo tanto Ss pertenece a Qs. No hay pasos contra las reglas, como se ve en la relación extrapolación.

Pero su premisa es per se falsa. Premise 1, “Todos los organismos que comienzan con A son aves”, no corresponde en el dominio de la Entidad, es una construcción lingüística; Premise 2, “Big Panda es un A-starter”, aunque establecido a nivel lingüístico, no corresponde a hechos biológicos. Así que este razonamiento funciona en términos formales, pero no significa nada en el dominio Entity.

La lógica de la forma demuestra que el “gran panda es un pájaro” es “derechamente derivado”, pero no puede responder a la pregunta si el panda grande es un pájaro o no. No es capaz de verificar que los Precedents 1 y 2 son las entidades requeridas para anchoas.

Cuando VE se enfrenta a una forma de razonamiento lógico, no verifica los pasos de extrapolación, pero primero compruebe si cada uno de sus locales se completa en el dominio Entity:

Para la primera condición, “todos los organismos que comienzan con A son aves”, VE realiza retroceso de recuperación. En el dominio de la Entidad, hay un gran número de organismos que comienzan con una A pero no aves: el agarre es reptil, Ant es insecto y Ape es mamífero. Debido a la existencia de reconvenciones físicas establecidas, esta reclamación fue encontrada “False” en el dominio Entity.

En el caso de Premise 2, “Big Panda es una criatura que comienza con una A”, VE localizará a la entidad “Big Panda” para confirmar su existencia en el dominio de la Entidad, pero determinará que su clasificación biológica (la Gran Panda es una sección del oso) no se relaciona con “Bioby comenzando con una A”. Por lo tanto, la premisa es igualmente no trabajada en el dominio Entity.

Cuando ambos requisitos estén determinados a ser falsos, VE no entrará en la fase de extrapolación. Exportará directamente un informe de juicio: este razonamiento es formalmente válido, pero la conclusión de ese razonamiento no puede ser juzgada como testigo de la verdad en el dominio de la Entidad.

### 2.4 La trampa de la consistencia semántica

La trampa más peligrosa es la armonía semántica.

Un sistema de charada que es autodepreciador, auto-apoyo y autocircunulación dentro de un símbolo del lenguaje da a la gente la ilusión de “valor de verdad suficiente”. Las ilusiones generadas por AI son las más indistinguibles de narrativas falsas que fluyen con lógica, consistencia interna y se ajustan plenamente a las expectativas del lector. No son fragmentos dispersos de información, sino bien codificados, comprensibles e incluso auto-defuminados.

Los semánticos nos dan una sensación de seguridad que es tan falsa como la probabilidad. Porque la autoconciliación nunca equivale a entidad ancladora. Un sistema puede ser perfecto para sí mismo mientras se vacía completamente en el dominio Entity. No corresponde a ninguna entidad real; es un juego de símbolos auto-ciclados.

Esta es la mejor operación de las estructuras que existen. No crea mentiras crudas, sino que crea otro conjunto de narrativas finas y confortables que hacen que la gente se sienta “razonable”. Se autentica dentro del límite de símbolo y nunca toca el dominio Entity. Y si una persona sólo tuviera el criterio de la semántica, nunca podría perforarla dentro del sistema. Porque no pudo encontrar la posición fuera del lenguaje que haría una apariencia falsa.

Lo que Ve va a hacer es proporcionar este alimentador.

No es un sustituto de la lógica, no es un sustituto de la búsqueda, no es un sustituto de la comprobación de hechos. Está restableciendo, donde todas estas herramientas han fracasado, un canal desde el límite del símbolo hasta el dominio Entity.

## 3. Los orígenes del VE

### 3.1 De la consistencia lógica a VE

Ha habido muchas teorías en la historia humana sobre el enfoque de la verdad, pero la mayoría de ellas comparten una premisa oculta: que las observaciones del valor de la verdad y los marcadores existen dentro del lenguaje.

Desde la filosofía de Platón hasta el espíritu absoluto de Hegel, desde los principios de prueba de lógica a textos postmodernistas, cada uno coloca la prueba de “real” en algún lugar dentro del sistema lingüístico de una manera diferente. La autenticidad de una propuesta puede determinarse analizando la relación interna dentro del sistema lingüístico. Los lógicas examinan si la forma de razonamiento es efectiva, los semánticos analizan la compatibilidad entre palabras y palabras, y los sistemaistas evalúan si una propuesta encaja con toda una red de creencias. Están todos atrapados en la línea de símbolos. Nunca dieron ese paso al mundo fuera del lenguaje.

Y comenzó con este "paso por paso".

Su punto de partida es una pregunta extremadamente simple y muy simple: cuando usted determina que una declaración es verdadera, ¿qué es lo que realmente decide?

Usted determina si la proposición es compatible en el sistema lingüístico, pero más bien si corresponde a una entidad física, entidad teórica, simbolismo o una entidad de experiencia, y sobre esa base juzgar si se ha nombrado en sus dimensiones respectivas, anclando y marcado como 'verdad atestiguada'.

### 3.2 El compromiso central del VE

No es un conjunto de teorías sobre la “verdad”, sino un conjunto de procedimientos de adjudicación ejecutables públicamente. Lo que hace es: cuando una declaración aparece ante ti, ¿cómo juzgas si es verdad? VE respondió probandolo en las dimensiones especificadas y exportándolo a la "verdad atestiguada" mediante un procedimiento de determinación ejecutable públicamente.

El proceso de adopción de decisiones para el EV consiste en los siguientes seis pasos:

Paso 1: prueba previa de la anticircuralidad

Antes de proceder al procedimiento de decisión, compruebe si existe una dependencia autodireccional o cerrada del anillo en la cadena de anclaje del sujeto PP. Si la cadena de dependencia está cerrada, el sistema no entra en una prueba de seguimiento y se juzga directamente como “lógicamente inválido” y termina el procedimiento. Esta regla se aplica a las proposiciones en todos los idiomas del tema, pero no a la meta-regla del propio marco del VE.

Paso 2: Ingrese la propuesta

Recibir el sujeto a determinar, y marcar su origen y tiempo de presentación. VE no analiza la credibilidad o fuente de la proposición, y cualquier propuesta puede entrar en el proceso de toma de decisiones.

Paso tres: Disociar la afirmación

Disassembly complex proposition P into a number of independently tried atoms asserting A1, A2,... An. Cada aserción de átomos debe apuntar a un objeto claro o estructura de relación.

Paso 4: búsqueda

Para cada átomo, Ai, en el dominio existencial especificado R (dominio de Entidad, dominio Simbólico, dominio observacional), recupera registros de anacronología de entidades que coinciden con esa reclamación. Retrieving requiere etiquetas de tiempo iguales T con números de versión para asegurar que el registro actual sea la versión válida más actualizada. La entidad depositaria de la verdad ancla los registros, no el tema en sí mismo, y por lo tanto se recupera a la “entidad” en lugar de “conclusión”.

Si el resultado de la búsqueda es "uncharning", el sistema no produce directamente "indeterminado" sino que etiqueta esta afirmación como "potencial nueva entidad" y entra en un proceso para crear una nueva entidad. Si se aprueba el acchining, el sistema genera registros de anchoronización temporales para la entidad y pasa al siguiente paso.

Paso 5: Determinación de la existencia

Sobre la base de los resultados de búsqueda de anclaje, la existencia real de la entidad se revisa bajo el dominio correspondiente R y la etiqueta T del tiempo. Los criterios para la existencia de pruebas varían según sus dimensiones:

In Enterability domain (R=E), relying on PHysicity, theoreticity and repeated testing of phenomenon;

En el dominio simbólico (R=S), confiando en la posición jurídica y lógica de un sistema de símbolos;

En el dominio observacional (R=O), basándose en la presunta verdadera apariencia de la experiencia de la primera persona, el juez debe ser la fuente de la experiencia; el observador no tiene derecho a acceder al canal de determinación del dominio observacional.

Si no se completa el anclaje, este paso no será dado.

Paso 6: Informe sobre el valor de la verdad

Genera un informe de valor de la verdad que contiene:

b) Atom claims pending determination of the subject matter and decomposed;

a) La condición de cada afirmación como independiente en cada dimensión (real/falsa/indeterminada);

Marca lógica inválida (si se activa en la primera ronda);

Caminos de grabación y prueba;

Marca temporal de tres dólares (texista de ocupación, tiempo de observación Tobserve, tiempo de decisión Tjudge);

Número de versión y descripción del sexo verificable. (Para los detalles completos de la aplicación, véase el capítulo 7)

El valor de la verdad triad se enumera por separado en el informe y no encaja en una sola conclusión. El tipo de valor de la verdad de la salida VE es "verdad atestiguada", que es el resultado de una decisión que se ha nombrado y probado. La verdad testimoniada no es para siempre real, sino en un estado abierto de "posiblemente constante": puede durar sobre el eje del tiempo, pero debe ser verificada en tiempo real para confirmar si sigue siendo válida. VE no produce "posiblemente constante" como un estado de determinación independiente, ni procesa la forma hasta el valor de la verdad; ambos son parte del fondo teórico y no entran en el canal de determinación. La "observación" del valor de la verdad significa en VE que el estado de existencia en el dominio Entity se mapea a dominio simbólico, permitiéndole ser nombrado, anclado y juzgando, en lugar de "ver con sus propios ojos".

### 3.3 VE y la correspondencia, coherencia, teorías pragmáticas y redundancia y la T-convención

En el verdadero espectro de la teoría del valor, VE es más cercano a la conformidad. Sin embargo, ha operado la “conformidad” de una manera nunca alcanzada por la doctrina.

La compatibilidad sostiene que una vida se llama verdad, y sólo cuando corresponde a los hechos. Pero la teoría de la conformidad nunca respondió explícitamente una pregunta clave: “¿Cómo puede ser probado en términos de “conformidad”? VE respondió esta pregunta usando la Doctrina Existente: La Conformidad no es un enfoque semántico vago, sino la precisión de la entidad en las dimensiones especificadas. Una misión titulada True, cuando y sólo cuando está usando una dimensión específica y una etiqueta de tiempo para anacronizar en una entidad de la vida real y completa la prueba de presencia. La coherencia ha permanecido en el nivel de “la propuesta debe corresponder a la realidad”, que VE convierte en un proceso de toma de decisiones ejecutable.

Es la visión coherente que una vida se llama verdadera, cuando y sólo cuando es compatible con todo el sistema de fe. VE no niega la validez de la integración en el dominio simbólico — un sistema de símbolos autoconformes puede establecerse dentro de él, pero no reconoce que la integración sea “valor verdadero”. Una proposición se puede integrar en el dominio simbólico, pero todavía puede ser falsificada o indeterminada en el dominio Entity. La integración es la condición para que un sistema de símbolos funcione, no la base para la determinación del valor de la verdad. Un sistema de ficción perfecto puede ser coherente, pero no es un mundo real.

Se considera práctico que una línea de vida es real y útil sólo en la práctica. Tampoco reconoce este criterio. Útil no es un atributo de valor de verdad, es una propiedad de herramienta. Una narrativa falsa puede ser extremadamente útil para consolar, preservar el poder y avanzar la acción. Pero "útil" no da un símbolo de suspenso anclando la teoría de la existencia. Si una proposición es “útil” no significa necesariamente que exista en el dominio Entity. “El proletariado es inmortal” por ejemplo. El eslogan fue extremadamente “útil” durante la era soviética, movilizó a las generaciones en producción y guerra, manteniendo el funcionamiento de los grandes Estados. En el marco de la teoría práctica, se consideró una vez “verdad”. Sin embargo, este acontecimiento histórico probable de la ruptura de la Unión Soviética llevó a un final definitivo ancla para la entidad que es “tal vez inmortal”. Es útil, pero es falso.

La teoría redundante se basa en la palabra “real”, pero no trata de las dimensiones en las que se establece “real”. El núcleo de la EE no es negar la palabra “real”, sino más bien distinguir entre tres sectores - cuando la teoría redundante dice que “la nieve es blanca” es verdadera y “sun es blanco”, VE dirá, “En el dominio Entity, la nieve es blanca; en el dominio observacional, la nieve es blanca; en el dominio simbólico, la nieve es blanca”. Las tres decisiones fueron independientes y sus informes de salida se presentaron por separado.

El T.P. de Taski es real. ⇔ P) comparte con VE una intuición de bajo nivel que “es verdad” no añade al contenido cognitivo. Pero el protocolo T permanece completamente dentro del dominio simbólico (R=S) - describe una relación de mapeo entre los niveles de lenguaje, y no se ocupa de la falacia fuera del idioma. Y Ve introdujo una triple extensión basada en el acuerdo T:

Tiempo: T acepta no tratar la cuestión del valor de la verdad con el tiempo, y VE escribe T en la fórmula como una condición para la determinación.

Física: El compromiso T es un mapa autoconformador del idioma, y VE requiere que el título debe existir en el dominio Entity.

Producción de tres niveles: T ha acordado exportar sólo un único valor de verdad, y VE ha probado por separado los resultados independientes en el dominio Entity, dominio simbólico, dominio observacional.

Así, VE no puede clasificarse como cualquiera de la teoría tradicional de la verdad. No es una continuación de la doctrina, ni una variación de la teoría coherente, ni una aplicación de la doctrina práctica. La teoría tradicional del valor de la verdad se ocupa principalmente de criterios de determinación de “valor verdadero” o “valor verdadero”, pero sobre la base de los cuales VE introduce más el marcador de tiempo T y triangulación para utilizar “observación” como punto de partida para la evaluación de la verdad. La "observación" en VE no es un sistema "visible", sino más bien la asignación del estado de presencia en el dominio Entity en una estructura testable por medio de un sistema de símbolos reutilizables que le permite ser nombrado, identificado y juzgado. VE maneja la verdad presenciada - es decir, si se ha observado, medido y probado una proposición en dimensiones específicas. No se trata de “posiblemente constante” ya que, en el marco del VE, ningún “real” no conservado puede entrar en el canal de determinación. La salida VE siempre es el resultado de una decisión que se ha nombrado y probado.

Sobre la relación entre la salida de tres niveles y el proyecto repositiry de la verdad:

La producción de tres niveles como determinación VE se mantiene a nivel teórico para determinar el estado de independencia en cada dimensión de la proposición. Pero en la construcción de ingeniería del repositorio de verdad, se registra y almacena principalmente como anclaje por el dominio Entity y dominio simbólico. La producción de dominio observacional no se almacena como un lote principal fuente de datos en la verdad y sólo existe como una capa auxiliar de certificación. Los registros almacenados en la verdad se registran principalmente como dominio de Entidad y anclaje del dominio simbólico, y el valor de la verdad del dominio observacional no está incluido en almacenamiento a granel sino sólo como confirmación teórica. Esta distinción permite a VE mantener su integridad teórica mientras que también está siendo operacionalizada por ingeniería.

## 4. El axioma central

### 4.1 El axioma de VE

El procedimiento VE se basa en un solo axioma irreducible.

Una proposición es verdadera si y sólo si está anclada a una entidad existente en el dominio pertinente.

VE distingue tres tipos de ancla por dominio. Entidades físicas o teóricas anclan reclamaciones en el dominio de la Entidad, entidades simbólicas en el dominio simbólico y entidades experienciales en el dominio observacional. Cada dominio rinde su propio juicio. Ninguno anula a los otros.

El axioma establece las condiciones fundamentales de la verdad metafísica. Como procedimiento, VE vuelve a ser testigo de la verdad, resultado cuyo referente ha sido nombrado, anclado, observado y probado.

VE emite juicios en los dominios de la Entidad, Símbolo y Observación.

VE proporciona una regla para asignar valores de verdad. Su alcance es la cuestión de cuándo una declaración puede ser juzgada verdadera.

La fórmula completa para la verdad presenciada sigue.

`True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Notación

P denota la propuesta que se examina.

R denota el dominio de adjudicación (Entity, Symbolic o Observational).

`T_exist` denota el tiempo de existencia.

`T_observe` denota tiempo de observación.

E denota la entidad a la que está anclada la propuesta.

Dos condiciones inseparables expresan el axioma.

Primero, anclando. Proposición P debe mapear precisamente a una entidad E. Esto puede ser un objeto físico, una entidad teórica, una entidad simbólica o una entidad experiencial. Debe ser posible identificarlo y localizarlo.

Segundo, existencia. La entidad anclada E debe existir en el dominio R especificado `T_exist` .

Ambas condiciones son necesarias. La falta de anclaje deja la proposición indeterminada. La ausencia establecida lo hace falso. Si el anclaje y la existencia sostienen pero la observación es incompleta, se suspende el juicio o la proposición permanece fuera del canal de adjudicación.

La consistencia lógica, la alta probabilidad y las creencias de la mayoría son insuficientes. VE requiere tanto anclaje como existencia.

La verdad en el dominio Entity requiere una cadena de fenómenos públicamente probables. La verdad en el dominio simbólico requiere una posición válida y consistencia dentro del sistema simbólico. Cada juicio es independiente. La verdad del dominio de la Entidad no necesita llevar un ancla simbólico. La verdad simbólica no puede garantizar la existencia física.

VE es un meta-framework y se encuentra fuera del alcance de su propio procedimiento.

### 4.2 La función de la verdad

La fórmula de verdad completa

`True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Interpretación

En el dominio R, con tiempo de existencia `T_exist` y tiempo de observación `T_observe` , la proposición P califica como verdad presenciada si y sólo si hay una entidad E a la que P está anclado, E existe en `T_exist` , y E se ha observado en `T_observe` .

Notación

P denota la propuesta que se examina.

R denota el dominio de adjudicación. `R_E` es el dominio Entity, `R_S` el dominio simbólico y `R_O` el dominio observacional.

`T_exist` denota el tiempo de existencia.

`T_observe` denota tiempo de observación.

E denota la entidad a la que está anclada la propuesta.

Cinco estados de salida

1. Verdadera (verdad atestiguada). anclaje, existencia y observación se establecen.

2. Falso. anclaje éxitos y la prueba de existencia establece ausencia.

3. Indeterminado por el anclaje fallido. El ancla no puede ser establecido.

4. fuera del proceso de evaluación. anclaje y existencia se establecen. La observación es incompleta y no hay cadena de inferencia de Li validada.

5. Sentencia sostenida. anclaje y existencia se establecen. La observación es incompleta, pero hay una cadena de inferencia de Li validada.

Posible persistencia de la verdad

La persistencia es una posible propiedad de un juicio verdadero con el tiempo. Una verdadera proposición puede permanecer fiel en un intervalo posterior, sujeto a pruebas renovadas. Esto es distinto de la suspensión o permanecer fuera del proceso de evaluación.

Timestamps and metadata

El tiempo del juicio `T_judge` pertenece a los metadatos del informe. Cada informe debe grabar `T_judge` por trazabilidad. Los tiempos de existencia y observación entran en las condiciones de verdad. El tiempo de juicio sirve sólo como un registro.

Separación del dominio y salidas independientes

Los dominios de la Entidad (`R_E`), de lo Simbólico (`R_S`) y de la Observación (`R_O`) se evalúan por separado. Ningún resultado sustituye a otro. Una proposición puede tener valores de verdad diferentes en cada dominio.

Ejemplos

Einstein murió. Verdadero (verdad atestiguada).

El actual Rey de Francia es calvo. Falso (anclado, con una prueba de existencia negativa).

La existencia de la constante de Planck depende de la observación consciente. Indeterminado por el anclaje fallido.

La vida basada en el carbono existe en un exoplaneta sin confirmar en la Vía Láctea. fuera del proceso de evaluación.

La velocidad de la luz era invariable en 1880. Sentencia sostenida (inferencia teórica disponible, observación experimental todavía pendiente).

Exención de nivel meta

VE es un meta-framework y se encuentra fuera del alcance de su propio procedimiento.

### 4.3 El axioma anticircularidad

#### 4.3.1 Definición de razonamiento circular

El razonamiento cíclico es una estructura lógica autoindicadora. Un sistema de charada o proposición, cuya legitimidad depende en última instancia de sí misma, constituye un argumento circular.

Las formas básicas son:

A es la razón por la que es verdad es debido a B.

B es verdad debido a A.

En mayor escala, puede expandirse en complejas cadenas circulatorias:

Una depende de B, B depende de C, C depende de D... y en última instancia D depende de A.

La forma más oculta de razonamiento circular no es una “me demostro” directa, sino el disfraz de las proposiciones originales como conclusiones finales a través de un conjunto de estructuras de razonamiento aparentemente independientes. No niega la regla de la lógica; a menudo es extremadamente lógico; en lugar de alejarse del argumento, se decora con el argumento. Su único defecto es que no puede encontrar ningún alimentador externo, no autónomo.

#### 4.3.2 Cómo funciona el cheque anticircularidad

El axioma anticircuraciado es un umbral difícil para el proceso de determinación VE: cualquier proposición que, si se encuentra que existe en una cadena de dependencia antes de entrar en la prueba, no va directamente a anclar búsqueda, sino que pasa por el anclaje externo. Si el ciclo está completamente cerrado y no tiene ningún alimento externo, la proposición está marcada como “lógicamente inválida” y no entra en el proceso de determinación posterior.

Yo. Principios básicos

El axioma anticircuraciado se puede expresar como una simple regla de decisión:

`True_obs(P, R, T_exist, T_observe) ⇒ ¬Circle(Dep(P), R, T_exist)`

Esta regla se aplica a las proposiciones en todos los lenguajes del objeto, pero no a las meta-reglas del propio marco del VE. Significa que si se descubre que una proposición es testigo de la verdad bajo los marcadores del dominio R y del tiempo, entonces la cadena de dependencia sobre su existencia debe ser no cíclica.

II. Procesos operacionales

Cuando el VE recibe una propuesta, el mecanismo anticirculidad comienza antes de probar:

El sistema sigue la cadena de dependencia sobre el tema hacia arriba y rastrea su estructura de apoyo paso a paso.

Si la cadena de dependencia se señala en última instancia, es decir, para formar un círculo cerrado, el sistema no termina inmediatamente la determinación sino que entra en la “regla de adjudicación externa del anclaje”.

Si hay por lo menos un nodo en el ciclo que se puede rastrear a una entidad externa, el ciclo es pre-pantallado y el sujeto se permite en el canal de determinación posterior.

Si el ciclo está completamente cerrado y no hay ancla externa, el sistema marca directamente el carácter como “lógicamente inválido”, sin entrar en la fase de inspección encorriente o existencial.

El proceso no implica juzgar el contenido de la proposición o examinar sus fuentes. Examina sólo una condición estructural: si la proposición es lógicamente autosuficiente y en qué condiciones se puede hacer externamente disponible.

III. EXCHANGE OF ACCOUNTS

Cuando el sistema detecta una cadena de ciclo de dependencia, no termina inmediatamente la determinación sino que verifica si al menos un nodo en la cadena es rastreable a una entidad externa. La inspección sigue los siguientes pasos y no puede ser transitada o intercambiada.

Paso 1: Posición de los ganglios del ciclo

El sistema marca todos los nodos participantes en la cadena de dependencia (A depende de B, B se basa en C y eventualmente regresa a A). Estos nodos constituyen el objeto de la determinación.

Paso 2: Compruebe cada nodo para el acceso externo

Para cada nodo en el ciclo N, el sistema realiza las siguientes pruebas:

Comprueba si el nodo apunta a una única entrada en el dominio Entity (%2) `R_E` ) o dominio simbólico ( `R_S` La entidad que ya está en medio del anclaje. N es considerado como "Extraordinario" si la entidad tiene un registro de anclaje claro en la verdad y el registro no está caducado.

Si la entidad a la que se refiere este nodo aún no ha completado el anclaje, sigue rastreando hacia arriba a lo largo de la cadena de dependencia de la entidad hasta que una entidad externa que ha completado el anclaje se encuentra o llega a un límite que no puede ser rastreado más.

Si, en el proceso de retroceso, se descubre que el nodo finalmente se apunta a sí mismo o a un nodo que también está en un anillo cerrado, entonces el nodo está determinado a ser "ninguna ancla externa".

Condiciones de frontera externa identificadas por el ancla:

El control de anclaje externo sólo se activa después de que el ciclo haya sido detectado, sin perjuicio del proceso de decisión sin una proposición cíclica.

El cheque es "Hay un registro de anacronismo de la entidad en su estado de verdad que no ha expirado" y no re-examinar la evaluación de la verdad de esa grabación. El registro de anclaje no explorado en el estado de la verdad es en sí mismo un registro de la decisión del VE y no rejuzga su verdadero valor en la etapa previa a la pantalla, siempre que exista y sea válido.

La entidad de dominio observacional no actúa como antcher porque el valor de la verdad del dominio observacional no entra en la verdad y no hay un registro de retroactividad pública.

Condiciones de terminación del backtrace: Cuando los retrocesos a un nodo en el dominio Entity o dominio simbólico sin ningún registro de anclaje y ninguna trazabilidad adicional de la cadena de dependencias, se considera que el punto nodal ha llegado a la frontera y está determinado no ser externo. La retroactividad se limita a la cadena de dependencia directa del ciclo y no es ilimitada.

Control de anclaje externo es una versión de traducción de una ejecución del tiempo pre-check. Si las actualizaciones posteriores del resultado de la verdad invalidan los registros de anclaje, la determinación del bucle no es revocada automáticamente sino que debe ser revisada en la próxima prueba previa.

Paso 3: Determinar si el ciclo pasa antes de la pantalla

Si al menos uno de los nodos tiene anachor, el bucle está pre-escribido para permitir el acceso al canal de determinación.

Si todos los nodos del ciclo no tienen ancla externa, el ciclo está determinado a estar completamente cerrado y marcado como "válido lógico" y no entra en el canal de determinación.

Ejemplo: comprobación de anclaje para legalidad del poder

Título: “La legitimidad del sistema X deriva de la legislatura. ”

Detección del ciclo:

La legitimidad del sistema X depende de la legislatura. Pero, “¿Es legítima la legislatura? “La misma necesidad de estar anclando.

Si la legislatura no depende de sí misma por su existencia, sino más bien del texto constitucional (documentos físicos) y los acontecimientos históricos de constitución del anacronismo en el dominio de la Entidad, no es un símbolo autoinfligido, sino una entidad con anachor fuera. La entidad tiene registros claramente anclados en la verdad y su estatus no está caducado, por lo que el título es pre-pantallado por anticircuracía.

Si la legitimidad de la legislatura sólo puede ser trazada a “sistema X reconoce la legislatura”, entonces la propia legislatura es un nodo circular dentro del sistema X, sin anclaje externo, y la proposición ha sido marcada como “lógicamente inválida”.

Las tres reglas de terminación del ancla exterior:

Regla I: Marca de huellas (prevención de retroactividad)

El sistema mantiene un "Current Backprint Pool". Cada vez que sube la cadena de dependencia a lo largo de un nodo, su único identificador (EID) se registra en una colección de huellas. Si el próximo nodo para ser trazado ya existe en esa colección de huellas, el sistema termina inmediatamente la trazabilidad de la rama y determina que es “no proporcionar un anclaje externo válido”.

Regla II: Aislamiento de la Timestamp (prevención de lapso de tiempo)

La validez del anclaje externo, que debe contener en la ventana de tiempo donde existe `T_exist` Dentro. Si el registro de anclaje externo achor X, su tiempo de observación `T_observe` Compara con el tiempo de decisión actual `T_judge` Hay "defectos temporales" o "defectos lógicos" que exceden el umbral establecido. X no se considera un anclaje externo válido para el ciclo actual. El umbral se establece por la política de mantenimiento de la verdad y el defecto no excede el ciclo de revisión de la entidad ' s dominio.

Regla III: bloqueo (prevención del anclaje inválido penetrante)

Cuando el sistema encuentra que un nodo en la verdad está marcado como "fuera del canal educativo", "indeterminado debido al esfuerzo fallido" o "lógicamente inválido," termina inmediatamente la terminación retroactiva de la rama, y se determina que la rama no ha proporcionado acceso externo efectivo.

Casos que contienen ciclos profundos:

Estructura de la cadena de dependencia:

Loop Node A se basa en el anclaje externo X.

Los registros de X apuntan a Y.

Está anclando registros apuntando a Z.

Los registros de Z apuntan a A.

Vía de determinación VE para la ejecución real:

El sistema intenta rastrear X.

Found `X→Y→Z→A` 。

Revise la colección de huellas y encuentre que A ya existe en el Backprint actual.

Regla I dispara: el sistema deja de ser retroactivo y determina que la rama “no proporciona un anclaje externo válido”.

El sistema vuelve a comprobar si otros nodos del ciclo tienen un achor externo independiente.

Si no hay otro ancla válido en todo el ciclo, el ciclo está determinado a estar completamente cerrado y marcado como "válido lógico".

IV. Una distinción clave

El axioma anticirculidad no niega arbitrariamente el ciclo. El ciclo es una estructura legítima y común en literatura, matemáticas, algoritmos, narrativas. VE rechaza la afirmación cíclica del valor de la verdad. Un ciclo puede ser autoconformado, puede ser internamente no controvertido, pero no puede demostrarse a sí mismo porque no tiene una presencia externa propia. VE no rechaza el sistema del ciclo en sí, sino su afirmación de “valor verdadero”.

V. La relación del axioma anticirculabilidad con el sistema de reciclaje

El axioma anti-Circularidad no identifica el sistema del ciclo como "falso" ni el sistema del ciclo como "indeterminado". Coloca directamente sistemas circulatorios libres de anachor fuera del canal de determinación VE y los marca como "válidos lógicos". Este enfoque significa que las narrativas legítimas que el viejo sistema dependía de la “autoindicación” para mantener se bloquearán directamente en VE en lugar de admitir o disolver de una manera dialéctica. La presencia del axioma de la circuncisión anati permite al VE completar el control estructural de la proposición sin caer en una polémica auto-defeadora.

#### 4.3.3 Probando una narración de legitimidad en VE

Para ilustrar la forma en que funciona el axioma anticircuralidad, ponemos a prueba una típica narrativa abstracta de legitimidad.

La narrativa está estructurada de la siguiente manera:

Título A: El sistema X es legítimo porque ha sido aceptado por todos.

Título B: Es aceptado por todos porque tiene legitimidad.

Estas dos proposiciones forman un círculo cerrado perfecto:

Legitimación, reconocimiento, legitimidad.

En el marco de la determinación del VE ', el sistema sigue esta cadena de dependencia hacia arriba: la legitimidad depende de la identidad y la identidad depende de la legalidad. Cuando se remonta al punto de partida, el sistema encuentra que el anclaje definitivo que encuentra permanece en sí mismo.

El sistema no termina la determinación inmediatamente porque detecta un ciclo, sino que entra en anchoas:

Nodos del ciclo de posicionamiento: Nodo A (legítimo) y Nodo B (identifique).

Revisa el exterior uno por uno

"Legalidad" se refiere a entidades que ya están activas en la verdad? Si no, entonces vuelve.

"Reconocer" se refiere a entidades que ya están activas en la verdad? Si no, entonces vuelve.

En el proceso de retroceso, se encontró que ambos fueron dirigidos en última instancia hacia el otro y no dejaron el círculo cerrado o llegaron a ninguna entidad externa.

Decisión: No hay achor externo para todos los nodos en el ciclo, que fue declarado completamente cerrado y marcado como "válido lógico".

En este punto, VE no diría “el sistema es malo” o “no tiene legitimidad”. Ve sólo dirá una cosa:

“La proposición no puede lógicamente demostrarse verdadera. ”

En otras palabras, el juicio del VE no es que sea incorrecto, sino que aún no ha completado ninguna invención externa en el dominio de la Entidad o dominio simbólico. Puede ser una estructura social funcional, puede ser un marco narrativo ampliamente aceptado, pero mientras no pueda apuntar a una entidad que no dependa de sí misma, no calificará para la Verdad Testificada en el canal de determinación VE.

Si en este anillo cerrado por lo menos un nodo es capaz de acceder a una entidad externa —por ejemplo, el texto constitucional y el acontecimiento histórico constitucional del dominio de la legalidad, o "identificar" anclando datos de comportamiento social verificables públicamente— el ciclo ya no será marcado como lógicamente inválido, sino que entrará en la fase posterior de anclaje de recuperación y presencia a través de pre-escrituración anticircural.

Esa es la esencia del axioma anticirculabilidad: sólo determina si el sujeto puede pasar o no la prueba estructural. No se enfrenta a ninguna posición, sólo requiere que cada propuesta que diga “real” debe responder a la misma pregunta:

¿Dónde está la propuesta?

## 5. Tiempo y verdad

### 5.1 Cómo cambia la verdad con el tiempo

En primer lugar, necesitamos distinguir entre los tres niveles de verdad: en forma, valor verdadero, verdad testimoniada y posiblemente constante. No son tres paralelos, pero el valor de la verdad es diferente en términos de existencia, percepción y orientación temporal.

Yo. Valor de la forma a la verdad: contexto teórico de no acceso al canal de determinación

En forma, el valor de la verdad es una contraparte potencial que puede existir en el dominio Entity independientemente del observador. La pregunta que respondió fue:

“Si no hay observador, ¿puede establecerse el asunto en sí mismo? ”

La respuesta es, es posible. Pero esta "posible" no es una decisión en sí misma, porque no podemos hacer anclajes y pruebas existenciales sin observarlos.

En forma, el valor de la verdad no es eterno. Se establece dentro de una ventana del tiempo y puede cambiar sin observador. El universo puede haber sido un “thorium” en los últimos tres mil millones de años, y luego convertirse en un “tungsten” en un punto de tiempo no merecido. En forma, el valor de la verdad es entonces sensible al tiempo, pero no depende de las observaciones.

VE no produce el valor de la verdad. Es sólo el fondo introspectivo del VE, que explica el estado de existencia “unomerecido pero establecido”.

Ii. Verdad testimoniada: Resultados reales de la decisión de salida VE

La verdad testimoniada es el resultado de una determinación que ha sido observada, probada y validada por un cuerpo inteligente. Es la salida "real" del programa de determinación VE.

Hay tres condiciones que deben cumplirse:

b) Establecimiento del anacronismo;

Existencia;

Se ha establecido una observación.

La verdad testimoniada no es eterna como verdadera. Sólo se encontró cierto en una ventana de tiempo y debe estar sujeto a la verificación continua en el futuro.

Por ejemplo, la presencia de un elefante es una verdad testimoniada. Se ha observado, se ha observado, está sucediendo. Pero no es constante: un elefante puede ser extinguido en el futuro, y su existencia es un estado físico temporal. Así que es sólo una verdad ingeniosa, no ser llamada "posiblemente constante".

III. Posibilidades: sólo la teoría es siempre verdadera

“Posiblemente permanente” no es un atributo temporal amplio, sino una etiqueta existencial muy fuerte. Se utiliza sólo para aquellos que han sido observados, han sido acchoring, actualmente son condenados por ser genuino y teóricamente constante valor de la verdad.

Es posible que debe estar satisfecho al mismo tiempo:

Observado: la entidad o relación del proyector ya está en canales de observación;

Anchoring: El título ha establecido relaciones de anclaje con la entidad real en el dominio Entity o dominio simbólico;

La corriente es verdadera: exportada como testigo de la verdad en el momento de la decisión Tjudge

Teóricamente constante: la proposición no describe un estado físico ocasional, temporal, sino más bien una entidad o relación que es universal y fundamental. No es un hecho local que “puede cambiar” en el marco teórico actual, sino una estructura permanente que sustenta otros hechos.

Por ejemplo:

La existencia del núcleo atómico: se ha observado en el dominio Entity, anclaje, es ahora real y es la estructura básica de la materia. No es un accidente, sino una entidad teórica. Así, la existencia de una “presencia nuclear atómica” tiene los atributos de posible perseverancia.

La mecánica de Newton en el universo: bajo condiciones más bajas, la cadena de fenómenos de la mecánica de Newton ha sido probada repetidamente y ahora es verdad. No falla porque un día una manzana no aterriza, y es constante en su propio área de aplicación. Así que pertenece a la posibilidad de perseverancia.

El contexto cosmológico de la relatividad: la cosmología del relativismo describe la cosmología que ha sido validada y validada en las actuales observaciones astronómicas. Es el fondo del universo, es teóricamente constante. Así que pertenece a la posibilidad de perseverancia.

Y la presencia de elefantes no es una posibilidad. Porque un elefante es una entidad biológica aleatoria y temporal que puede ser extinguida y no tiene certeza teórica. Es sólo una Verdad Testimoniosa.

Por lo tanto, “posiblemente constante” no es sinónimo de “verdad atestiguada”, mucho menos “realidad merecida”. Es una pequeña parte de la verdad presenciada: aquellos que en teoría son siempre verdaderos. Debe haber sido ya observado con anclas, pero no todas las observaciones son elegibles para esto.

IV. Ejemplos de relativismo

En la relatividad, por ejemplo, se deben distinguir cuatro puntos de tiempo:

En ese momento, en 1880, la perspectiva de la sentencia era:

En el sistema de símbolos de 1880, la "relatividad" del firmante aún no ha entrado en dominio simbólico;

En ese momento no había relatividad entre el lenguaje y la cultura.

Por lo tanto, el título no pudo completarse en ese momento, con una salida de "indeterminado".

No es "falso" ni "fuera de adjudicación".

Porque “fuera del proceso de evaluación” requiere que se establezca el anclaje, mientras que entonces no se ha creado el anclaje.

Perspectiva retrospectiva 2026:

Sabemos ahora que la relatividad describe la presencia del relativismo en 1880;

Desde el punto de vista actual, tenía un "atributo potencialmente constante" en 1880.

Sin embargo, el entonces VE no podía exportar este atributo y sólo 'indeterminado'.

Decisión posterior a 1915:

Se observa, denomina, prueba y valida la relación;

La salida es 'verdad atestiguada';

Desde este momento, tiene el atributo “posiblemente constante” en el sentido de la determinación actual: puede seguir siendo cierto en el futuro pero debe ser verificado en tiempo real.

Futuro:

Si el relativismo es falso en el nuevo experimento, entonces se colapsa a "falso" en la prueba VE.

Por lo tanto, la probabilidad de perseverancia depende del punto en que se tome la decisión. La persistencia potencial de la retroactividad debe distinguirse del de la determinación actual y no puede confundirse.

V. Naturaleza dinámica del valor de la verdad

El valor verdadero puede existir independientemente del observador (en forma, verdadero valor), pero la determinación del valor de la verdad - es decir, "Está marcada como verdadera" - depende siempre de un programa de verificación ejecutable y verificable (verdad atestiguada).

VE no reconoce un verdadero valor del tiempo de salida. Cuando se descubre que una proposición es verdadera, el “real” también debe indicar bajo qué plazo, en qué dimensión y en qué observación se basó.

Por ejemplo, el título “Los humanos han establecido una base permanente en Marte”:

A principios del siglo XX, el título fue falsificado en el dominio Entity porque la raza humana en ese momento no tenía todavía la capacidad de hacerlo.

En el momento de su existencia actual, Texist = 2026, la proposición sigue siendo falsa pero se ha establecido su relación de anclaje - apunta a una entidad identificable. Sólo porque la entidad no existe actualmente, ahora es falsa.

En el futuro, si se construira la base de Marte, se convertiría en realidad.

Esta es la dinámica del valor de la verdad. No es el tema de un cambio en sí mismo, pero la entidad de anclaje en él ha cambiado con el tiempo. El estado físico cambió, la verdad cambió.

No hay verdad eterna.

En forma, la verdad se cambia a sí misma y la verdad presenciada también necesita ser verificada continuamente. Puede ser sólo "real actual y aún no observado para cambiar".

Ve no reconoce la verdad eterna. Todo el valor de la verdad es una realidad con un tiempo, son observaciones bajo tiempos.

El verdadero significado del mensaje en el VE nunca es "el nombre de la vida es la verdad" sino:

“Esta proposición es verdadera bajo Tjudge, en este dominio R, en el momento de la existencia del texista, en el tiempo de observación de Tobserve. ”

En este caso, la determinación del valor de la verdad es retroactiva, verificable y comprobada en una ventana temporal. Ese es el cronograma de tres dólares que existe a nivel de ingeniería.

### 5.2 El significado de la ingeniería del marcador de tiempo T

En la fórmula de sentencia de VE, el timetamp no es decoración. Es una condición ineluctable de la ingeniería.

La determinación completa es:

`True_obs(P, D, T_exist, T_observe) ⇔ ∃E [Entity(P, E, D, T_exist) ∧ Exists(E, D, T_exist) ∧ Witnessed(E, D, T_observe)]`

Tiempo de determinación `T_judge` No entre en la condición de valor de verdad, pero entra en una condición sexual verificable. Debe ser registrado en los metadatos del informe de valor verdadero como un momento para determinar las acciones.

En tres dólares, timetamp:

Tiempo de existencia `T_exist` Una ventana para la presencia de entidades ancladoras en su dominio correspondiente, es decir, una ventana de tiempo donde se examina la entidad o evento al que se refiere el título.

Tiempo de observación `T_observe` Para registrar el tiempo cuando la entidad es nombrada por un cuerpo inteligente, observó y completó el anclaje.

Tiempo de determinación `T_judge` para marcar el tiempo exacto de ejecución de esta determinación por VE.

El tiempo de existencia responde: “Preguntamos qué hora no existe”, y el tiempo del juicio responde: “¿Cuándo hacemos esta determinación?”. Pueden tener los mismos valores, pero la semántica debe ser separada. En particular, en el caso de la retroactividad, el tiempo de existencia puede haber sido un año determinado y el momento de adjudicación es ahora.

La función del temporizador es documentar claramente bajo qué plazo se hizo esta determinación. Despoja el valor de la verdad de una ilusión de "Eternalidad" y lo convierte en una cadena retroactiva, verificable, renovable de juicio.

Timestamp tiene tres dimensiones en ingeniería.

Primero, prevenga la solidificación del valor de la verdad. Una determinación sólo puede representar el punto de tiempo en que se hizo. A medida que el tiempo avanza y los cambios del estado físico, ya no se pueden establecer juicios antiguos. Sin tiempostamp, la gente tomaría un "real" anticuado como un "real" permanente. Tres dólares, tiempostamp requiere que sepamos qué período de existencia, qué observaciones y qué decisiones se tomó este "real".

En segundo lugar, la prevención de los swaps transtemporales. Es una propuesta real, probablemente sea falsa; es una proposición real ahora, y el futuro podría ser indeterminado. El Timestamp nos impide pasar el juicio de una era a otra. Nos obliga a enfrentar un hecho: lo mismo, en diferentes momentos, puede tener verdades completamente diferentes.

Tercero, que se revise la verdad. ¿Cuándo llegó un juicio? ¿Sobre qué base? Timestamp proporciona estos tres nodos. Cuando el juicio es actualizado y revocado, podemos seguirlo. `T_exist` 、 `T_observe` 、 `T_judge` Retroactividad: si el estado de existencia ha cambiado o no se han establecido condiciones de observación, o el error mismo.

"Posiblemente constante" es tan importante como el timetamp. Tal vez no sea un estado de valor de verdad. Es un atributo "real" en el eje del tiempo. Simplemente indica que la verdadera naturaleza de la determinación actual puede continuar, pero esta posibilidad debe ser confirmada por la verificación continua del tiempo. Sin tiempostamp, "quizás" se desliza hacia la "Verdad Eterna". Timestamp es la valla entre "posiblemente constante" y "verdad de resistencia".

Así que, timestamp es la clave para Ve convirtiéndose en una herramienta operativa. Libera el valor de la verdad de la ilusión de la verdad eterna en una cadena de juicio que puede ser trazado, revisado, actualizado y evolucionado con el tiempo. La introducción del temporizador de tres dólares ha permitido al VE acomodar tanto las ventanas existentes, observando ventanas y adjudicando ventanas, estableciendo así la base de ingeniería para la evolución de la sección posterior “Valor verdadero con el tiempo”.

## 6. Los cuatro dominios de VE

El proceso de determinación VE no funciona en una sola dimensión. Una proposición puede ser falsa en el dominio de la Entidad, verdadero en el dominio simbólico, indeterminado en el dominio observacional - estos tres estados pueden establecerse simultáneamente, independientes entre sí y no contradictorios.

Este capítulo divide el límite de determinación del VE en cuatro categorías. Cada circunscripción tiene criterios independientes para la determinación y las condiciones fronterizas. El dominio de la Entidad es una prueba para la física y la entidad teorética disponibles públicamente, pero no es la dimensión “solamente verdadera”, sino más bien la base necesaria para determinar cómo proceder. El dominio simbólico maneja lenguaje, símbolos y comunicación intracultural, el dominio observacional maneja la apariencia real de primera persona ' s supuesta experiencia, dominio del Real es el resto de la tríada que nunca se puede agotar en su determinación.

Los cuadriláteros no son categorías paralelas, sino procesos de determinación se aplican en la delimitación de límites en diferentes regiones donde existen. El VE no intenta eliminar las diferencias entre las comunidades, ni hace cumplir la armonización de sus conclusiones. Su tarea es registrar honestamente, en las fronteras de cada frontera, hasta qué punto puede llegar y el silencio delante de él.

### 6.1 El dominio Entity

#### 6.1.1 El papel del dominio Entity

El dominio de la Entidad es un dominio público-probabilidad en el modelo de determinación de cuatro niveles. No depende del juicio subjetivo de un observador en particular, sino que se basa en caminos observacionales que pueden repetirse públicamente. Su existencia está formada por la fisicalidad y la teoricidad.

El criterio para la determinación del dominio de la Entidad no es “ya sea o no conocido por un observador particular”, sino más bien “sea o no que pueda ser probado públicamente”.

La prueba - si una entidad puede ser observada, reconfirmada o identificada indirectamente a escala pública o mediante modelos teóricos- es la base más fundamental para la determinación. El campo magnético es invisible, pero puede ser probado; el campo gravitacional no puede ser tocado, pero se puede medir; la estructura económica no se puede filmar directamente, pero se puede rastrear. Mientras una entidad deja rastros visibles en el nivel de fenómenos, cae dentro del alcance del dominio Entity. Las percepciones son un punto de partida testable, pero la determinación se basa en probabilidades en lugar de en una percepción personal de un observador particular.

La testabilidad del dominio de la Entidad está igualmente ligada por el plazo: si una entidad puede ser probada públicamente, en el tiempo especificado de existencia `T_exist` tiempo de observación `T_observe` y el calendario de la decisión `T_judge` . Creado dentro de la ventana del tiempo. Esto significa que la verdad del dominio de la Entidad no es un atributo estático del tiempo, sino que debe ser confirmada una y otra vez en el tiempo.

#### 6.1.2 Entidades físicas y teóricas

El dominio de la Entidad contiene dos tipos de entidades que pueden ser incluidas en el proceso de determinación, pero de diferentes maneras.

Categoría I: UNIDAD PHYSICA

Incluye todos los objetos y eventos físicos que se pueden observar directa o indirectamente. Un teléfono celular, una explosión, una estrella, un organismo -- confían en observaciones sensoriales y mediciones físicas, el camino más corto para ser probado, el más directo.

Categoría II: intestación natural

Incluyendo todas las entidades que no pueden ser observadas directamente, pero se identifican indirectamente a través de la caín de fenómenos y modelos lógicos. Gravity field, electronics, market balance, social structure, residual value - no pueden ser “seed”, pero puede ser “anchoring”. La prueba es crear un modelo teórico y verificar si los fenómenos predichos por el modelo se repiten en el dominio Entity. La autocompasión de la entidad teórica depende no de una confirmación sensorial directa, sino de un encuentro continuo entre predicciones teóricas y fenómenos observables.

La entidad natural entra en el dominio Entity y debe pasar de fenómenos. Ninguna posibilidad de fenómenos ' s entidad natural, pero sólo en dominio simbólico, y ningún acceso al canal de determinación.

La física co-constituye objetos de anclaje con teoricidad. Ambos están sujetos a un temporizador de tres dólares, que está sujeto a inspección anticircural y puede ser degradado o modificado.

#### 6.1.3 Cadenas de fenómenos como la ruta hacia el dominio Entity

La entidad original entra en el dominio Entity y debe pasar un examen público de los fenómenos.

Caín de fenómenos es una cadena de eventos observados independientemente que proporciona soporte de anclaje para el dominio Entity. Por ejemplo, “valor residual”:

El valor original: el valor residual.

Cadena de fenómenos. Los trabajadores contribuyen sustancialmente al trabajo → salarios bajos para los trabajadores → Los capitalistas obtienen enormes ganancias.

Anclaje: El significador "valor residual", la angchoring es una observación repetitiva de las "asimimetrías entre la entrada laboral y el pago".

A través de este sistema de fenómenos, el valor residual no requiere ningún preset teórico ni un criterio de valor, y se puede obtener un punto de partida retroactivo en el dominio Entity. Ya sea que se interprete como “explotación” cae dentro del alcance de la teoría posterior; sin embargo, ya no está en el dominio simbólico como consecuencia.

Del mismo modo, el campo de gravedad es en sí invisible, pero sus fenómenos predichos —aterrizamientos de manzana, órbitas planetarias, curvas de luz— constituyen un caín completo de fenómenos, lo que hace que el campo de gravedad sea legítimo en el dominio de la Entidad. Sin la entidad natural de fenómenos, reducido al símbolo puro y incapaz de entrar en el canal de determinación del dominio Entity. Ve sólo juzgará si la entidad natural tiene una caina trazable de fenómenos, y no la fuerza del caín de los fenómenos en contraposición a otros marcos teóricos. Diferentes tipos de intensidad pueden tener caín de fenómenos, pero todos cumplen las condiciones mínimas para entrar en la prueba de dominio Entity.

La entidad original, que pertenece a la Verdad Testimoniosa, se completa por elección de fenómenos. No son eternamente reales, pero están en un estado de apertura real potencialmente constante: a través de la validación dentro de la ventana actual del tiempo, pero en cualquier punto en el futuro, una vez que la cadena de fenómenos se rompe o está cubierta por nuevos fenómenos, su verdadero valor será rebajado o modificado. Por lo tanto, la entidad teorética también está obligada por un cronograma de tres dólares, que debe ser verificada continuamente bajo tres ventanas: el tiempo de existencia, el tiempo de observación y el tiempo de determinación, y no puede considerarse como una vez por todas.

#### 6.1.4 Donde la Entidad y los dominios simbólicos se reúnen

La autoconciliación del dominio de la Entidad y el dominio simbólico es el resultado de una determinación en diferentes dominios, ambos no están comprendidos entre sí. En la salida predeterminada del proyecto, el dominio Entity generalmente se da prioridad, pero esto no significa que el valor de verdad de dominio Entity es más alto que la autoconformidad de dominio simbólico en el nivel teórico. Una entidad natural, si se completa en el dominio de la Entidad, está obligada a ser expresada también en dominio simbólico; pero una entidad completamente autoconciliada en dominio simbólico no garantiza que tenga ninguna contraparte en el dominio de la Entidad.

Un conjunto perfecto de ficciones se puede cerrar lógicamente en el sistema de idiomas, pero puede que no haya ningún ancla en el dominio Entity. Ve probado en el dominio Entity como una correspondencia entre el sujeto y la existencia, no una referencia entre el sujeto y un texto existente.

#### 6.1.5 El dominio Entity y los otros tres dominios

El dominio de la Entidad es la capa de decisión predeterminada para el programa de determinación VE en la aplicación del proyecto, pero no la única. Su función no es cubrir otros dominios, sino proporcionar un punto de partida operacional para la prueba de proposiciones.

La relación entre el dominio Entity y otras triadas puede resumirse de la siguiente manera.

La relación con el dominio simbólico. La teoréticaidad del dominio simbólico debe pasar una prueba pública si debe ser legalizada en el dominio de la Entidad. Ningún símbolo de fenómenos, sin embargo cómodo en el sistema de idiomas, sólo puede encontrarse en dominio simbólico y no puede entrar en el canal de determinación del dominio de la Entidad. El dominio de la Entidad no confía en el dominio simbólico para definir su propia prueba, ni el dominio simbólico depende del dominio de la Entidad para mantener su autoconformidad lógica. No hay prioridad entre los dos, excepto una distinción funcional entre “acordar si elegir o no fenómenos”.

La relación con el dominio observacional. El dominio de la Entidad proporciona una referencia externa probable para algunas de las experiencias inherentes en el dominio observacional, pero el valor de la verdad en el dominio observacional no depende de la confirmación del dominio de la Entidad. El dolor es real en el dominio observacional, y no se necesitan indicadores físicos del dominio Entity para probarlo; los sueños son verdaderos en el dominio observacional, no apoyados por el dominio Registros Físicos de la Entidad. El dominio observacional no se desplaza por el campo de la experiencia: Las experiencias de dominio de Entidades comparten con emisores de dominio simbólico. Los fenómenos observacionales en el dominio Entity pueden corresponder, en parte, a la experiencia del dominio observacional, pero esta correspondencia no es automática ni de un solo sentido.

La relación con el Real. El dominio de la Entidad y el dominio del Real no son áreas completamente separadas, sino el estado del mismo objeto durante el proceso de determinación. El dominio de la Entidad es su apariencia bajo condiciones probables; el dominio del Real es el resto de él que no se puede agotar completamente en un sistema de símbolos. Se distinguen de dos firmantes, no porque apuntan a diferentes objetos, sino porque el mismo objeto presenta dos situaciones diferentes en su determinación: cuando se prueba, si ha sido juzgado y condenado por ser “existente”, aparece como dominio Entity; cuando se describe, abordado, pero nunca completamente cubierto, aparece como dominio del Real. El dominio de la Entidad es una manera de aparecer, no su simplificación o sustitución. El dominio del Real no es algo que existe “además del dominio de la Entidad”, sino un objeto residual que no puede ser expuesto cuando está completamente agotado en el sistema de símbolos. La necesidad de esta distinción se deriva del límite del procedimiento de determinación VE: VE puede completar una completa determinación en el dominio Entity, pero no puede agotar el objeto que ha probado al completar la determinación. Cada decisión tocará a una entidad, cada una de las cuales dejará un superávit que no puede ser cubierto por la determinación. Por lo tanto, el dominio Entity es la parte que VE puede manejar, y el dominio del Real es la parte donde VE no puede tragarlo completamente. Los dos referentes son los mismos, y la distinción es sólo "si han sido cubiertos por la prueba VE".

### 6.2 El dominio simbólico

#### 6.2.1 El papel del dominio simbólico

El dominio simbólico es el dominio de idiomas, símbolos, reglas, compromisos culturales y su relación lógica interna. No depende de la experiencia subjetiva de un observador en particular, ni depende de las probabilidades de su entidad física. Se basa en el funcionamiento compartido de la comunidad lingüística, un sistema de símbolos que existe antes del nacimiento de un individuo y continúa operando después de su muerte.

Un teorema, un conjunto de leyes, un concepto cultural y un marco narrativo son todas las entidades del dominio simbólico. Son intocables, pero operan en el sistema de símbolos públicos. El dominio simbólico no es un alias “falso”; tiene su propia verdad —que no viene de la existencia física, sino de la posición y lógica legítima dentro del sistema de símbolos.

#### 6.2.2 Criterios para juicios en el dominio simbólico

La determinación del dominio simbólico también está sujeta a la marca de tiempo. La ubicación legal y la coherencia lógica de un símbolo se establece en el sistema lingüístico y la biblioteca cultural dentro de una ventana determinada en un momento dado. El mismo símbolo puede haber adquirido o perdido su lugar legítimo en diferentes momentos, y por lo tanto la decisión de dominio simbólico debe indicar también su tiempo de existencia previsto, texista y Tjudge. La convergencia del punto de partida para Tobserve y Texist en el dominio simbólico es la consecuencia lógica de cómo existe la entidad símbolo y no constituye una desviación de la fórmula central. Aún deben cumplirse las condiciones de observación en la fórmula básica, con un simple etiquetado para la presentación de informes de salida.

Además, la prueba lógica de autoconformidad del dominio simbólico no es un sustituto para el pre-check ananticircurality. Si una cadena de dependencia se forma dentro del dominio simbólico, el sistema no entra en la prueba lógica de autoconformidad sino que es procesada directamente por axioma ananti-circuracy: ninguna etiqueta circular de anclaje externa es lógicamente inválida; hay un bucle de anclaje externo que permite el acceso a canales de determinación subsiguientes. La autoconformidad lógica se aplica solamente a la proposición de que no hay ciclo de dependencia en la cadena.

#### 6.2.3 La independencia de la verdad simbólica

El dominio simbólico tiene una realidad independiente que no depende enteramente del dominio Entity.

“El unicornio tiene un ángulo” se falsifica en el dominio Entity porque no hay organismos en forma de caballo unicorned. En el dominio simbólico, sin embargo, “unicornio” es una entidad cultural legítima y se define como un unicornio con un unicornio de organismos en forma de caballo”, por lo que “unirnio tiene un cuerno” es cierto en el dominio simbólico.

“Hamret es el Príncipe de Dinamarca” fue falso en el dominio Entity porque no había ningún príncipe danés llamado Hamlet en la historia. Sin embargo, Hamlet es una entidad jurídica en la literatura mundial y tiene una ubicación bien establecida y estructura narrativa retroactiva en el dominio simbólico, por lo que la proposición es verdadera en el dominio simbólico.

Hay muchas verdades en el dominio simbólico. No necesitan presencia física, sólo necesitan legitimidad dentro del sistema de símbolos. Si VE no reconoce esto, no será capaz de lidiar con la literatura, la ley, las matemáticas, narrativas históricas o cualquier valor de verdad en los idiomas cotidianos.

#### 6.2.4 Riesgos en el dominio simbólico

La autoconformidad de dominio simbólico es también su lugar más peligroso.

Un sistema de ficción completamente autoconciliado que se puede configurar en dominio simbólico sin ninguna contraparte en el dominio Entity. Cuando estos sistemas son aceptados como “hechos”, pueden, a su vez, inapropiarse indebidamente de la percepción del dominio de la Entidad y oscurecer la conexión entre un individuo y la realidad.

Ideología, mitos de consumismo y defensa sistemática son el producto del autociclo de dominio simbólico. Su valor de verdad proviene de sí mismo, sin apoyo externo de los fenómenos. La misión de VE en el dominio simbólico no es negar estos sistemas de símbolos, sino revelar su naturaleza: ¿son las verdades legítimas del dominio simbólico o un sistema ficticio autoconformador?

Un sistema de símbolos es una construcción de dominio puramente simbólico cuando viene enteramente de sí mismo y no tiene caín externo de fenómenos. Puede configurarse en dominio simbólico, pero no puede confundirse con la verdad del dominio de la Entidad. Este nombre erróneo pertenece al límite equivocado, y VE lo marcará como un falso o indeterminado en el dominio de la Entidad, pero no negará su lugar legítimo en el dominio simbólico.

No todas las estructuras de dominio simbólicas que carecen de caín de fenómenos están implicadas en las narrativas que forman anillos cerrados de la cadena de dependencias y utilizan este anillo para reclamar su verdadero valor. Un sistema puramente simbólico de ficción de dominios que no desencadena el axioma de la anati-circulidad mientras no forma un anillo de autodirección; se limita al dominio simbólico y no reclama fronteras cruzadas.

#### 6.2.5 El papel del dominio simbólico en la adjudicación

El dominio simbólico se determina como un procedimiento de prueba independiente realizado por VE en el nivel de idioma y símbolo. No depende de experiencias de primera persona en el dominio Entity de observaciones físicas o físicas. La prueba es si los símbolos mismos se encuentran válidamente ubicados en el sistema de idiomas y si son compatibles durante su evolución. Dominio simbólico ' s decisión se ejecuta en paralelo con el dominio de la Entidad y el dominio Observación, independientemente de los resultados de cada uno.

La determinación del dominio simbólico también está sujeta a la marca de tiempo. La ubicación legal y la coherencia lógica de un símbolo se establece en el sistema lingüístico y la biblioteca cultural dentro de una ventana determinada en un momento dado. Por lo tanto, el dominio simbólico ' s decisión debe indicar su tiempo de existencia, Texista y Tjudge. En el dominio simbólico, el símbolo 's tiempo de observación Tobserve básicamente coincide con el punto de partida de la presencia texista ' s para que el informe de salida pueda simplificar la etiqueta pero las condiciones para las observaciones deben cumplirse.

Además, el dominio simbólico determinó que también era necesario pasar la prueba previa de ananticircuralidad. Si una cadena de dependencia se forma dentro del dominio simbólico, el sistema no entra en la prueba lógica de autoconformidad sino que es procesada directamente por axioma ananti-circuracy: ninguna etiqueta circular de anclaje externa es lógicamente inválida; hay un bucle de anclaje externo que permite el acceso a canales de determinación subsiguientes. La prueba lógica de autoconformidad se aplica solamente a la proposición de que no hay ciclo de dependencia en la cadena.

La decisión del dominio simbólico consiste en dos pasos separados:

Paso 1: Verificación de ubicación legal.

El VE comprobará si los símbolos que se utilizarán para el título son identificables legalmente en el actual sistema de idiomas o biblioteca cultural. Si un símbolo no está incluido en el diccionario, no se utiliza en las tradiciones académicas o literarias y no tiene coordenadas semánticas estables en el contexto cultural actual, no califica para la prueba lógica de autoconformidad. La "ubicación" del símbolo en el sistema lingüístico se determina no por el hecho físico del dominio Entity, sino por la historia de uso compartido de esa comunidad lingüística.

Si no se aprueba el cheque de ubicación válido, el título está marcado como "indeterminado" en dominio simbólico porque la relación de anclaje no ha sido establecida.

Si se aprueba un cheque de ubicación válido, el símbolo estará calificado para entrar en dominio simbólico para determinar el canal y pasar al siguiente paso.

Paso 2: Prueba lógica de autoconformidad.

VE comprobará si hay alguna contradicción en la evolución del título dentro del sistema de símbolos. Si el título crea una contradicción irresolvable dentro del sistema lingüístico, se define como un “falso” en dominio simbólico; si no hay contradicción en el proceso, el título puede ser considerado “real” en dominio simbólico a través de una prueba lógica de autoconformidad (siempre que tanto la ubicación legal como las condiciones de existencia sean establecidas).

No hay alternativa entre la prueba de ubicación legal y la prueba lógica de comunicabilidad. El primero decide si “el símbolo pertenece al sistema” y el último decide “es el sistema capaz de crear una estructura narrativa no controvertida alrededor del símbolo”. Juntos, constituyen el proceso completo de determinación del dominio simbólico.

Después de que se haya completado la decisión de dominio simbólico, VE producirá sus conclusiones junto con las del dominio de la Entidad y el dominio observacional. El valor de la verdad del dominio simbólico no se actualizará automáticamente por el resultado de la decisión de dominio de la Entidad, ni será cubierto por el resultado de la decisión de dominio observacional. Una proposición se puede falsificar en el dominio Entity, genuino en el dominio simbólico, indeterminado en el dominio observacional - cada uno de los cuales es independiente y forma un estado de existencia en diferentes dominios existentes.

La interfaz entre dominio simbólico y dominio de la Entidad:

No hay una sola conexión entre dominio simbólico y dominio de Entidad. La correspondencia entre ellos depende de la naturaleza de la entidad a la que se refiere el símbolo:

Si el símbolo apunta a una entidad física observada directamente (por ejemplo. “Ethic elephant”, “Earth”, “Water”), se combina con “directing” en un dominio Entity sin necesidad de modelos teóricos adicionales. La prueba es si la entidad puede ser detectada directamente por sentido o instrumento en el momento de su existencia actual. Si es así, su posición legal en dominio simbólico y el estado de existencia en el dominio de la Entidad se determinan independientemente.

Si el símbolo apunta a una entidad teórica (p. ej. “campo de gravedad”, “valor residual”, “electrónico”) que no puede ser observado directamente y sólo se puede inferir indirectamente de modelos teóricos, obtiene anclaje a través de “cadena de fenómenos”. Caín de fenómenos es una cadena de eventos observados independientemente que proporcionan soporte de anclaje para el dominio Entity. El establecimiento de una entidad natural en el dominio Entity depende de si los fenómenos que predijo pueden ser probados nuevamente.

Si el símbolo apunta a una estructura puramente simbólica que no es física ni teórica (por ejemplo. “unicorn”, Hamlet), no tiene una interfaz con el dominio Entity y sólo puede permanecer en el dominio simbólico.

El dominio simbólico es el suelo en los cuatro mundos que hace posible el lenguaje. Permite que la gente hable, pero también permite a las personas crear ilusiones en su idioma. Es ambos un límite donde VE debe ser rigurosamente probado y un límite donde VE debe ser cauteloso. La decisión de dominio simbólico no proporciona conclusiones sobre el mundo físico, pero proporciona información sobre si existen estructuras lingüísticas.

### 6.3 El dominio de observación

#### 6.3.1 El papel del dominio observacional

El dominio observacional es el dominio de primera persona donde la experiencia es visible directamente.

No se trata de la prueba de la fisicalidad, no se ocupa de la autoconformidad de los símbolos del lenguaje. Se trata de un solo objeto: lo que está pasando aquí, ahora mismo. Dolor, enojo, amor, miedo, sueños, instintos, recuerdos y deseos pertenecen a la entidad de dominio observacional. No existen en la forma de una piedra o un símbolo, pero en la forma de una primera persona ' s experiencia. Las condiciones para su establecimiento no son “disponibles al escrutinio público”, sino “presentadas en lo que la primera persona llama un campo sensorial”.

El dominio observacional no depende de pruebas externas o estándares públicos para confirmar su verdadero valor. Se basa en la propia confirmación del experimentador de su estado.

El dominio observacional no presupone la existencia de una persona experimentada. Mientras exista una persona experiencial con la primera persona en un mundo conocido como campo sensorial, tiene dominio observacional. Los empiristas pueden existir en el dominio Entity o en el dominio simbólico. Por lo tanto, el dominio observacional contiene dos tipos de ejemplos:

Cuando un individuo experimentado es un individuo real en el dominio Entity, su dominio observacional;

El dominio observacional es un dominio simbólico anidado dominio observacional cuando la persona que lo experimenta es un carácter ficticio, sujeto narrativo u otra experiencia construida.

La diferencia entre ambos, que pertenecen al mismo dominio observacional, se encuentra en el dominio del experiencial. Anidación de dominio simbólico El dominio observacional no es un “dominio ficcional”, sino la apariencia real del dominio observacional dentro del dominio simbólico. Por ejemplo, la ira de Gwen, como experiencial en el mundo narrativo, fue verdaderamente establecida en el dominio observacional, aunque no existió en el dominio de la Entidad.

El dominio observacional es la clave para el reconocimiento del VE de un dominio de una sola palabra. Por ejemplo, cuando AI se ocupa de la declaración “Soy feliz”, si no tiene un dominio observacional, AI puede malcularlo como un hecho de dominio entity para probar el indicador físico de “felicidad” o evidencia de comportamiento externo; o mal cálculo como símbolo de dominio simbólico para probar la definición de “felicidad” en el diccionario. Todo esto conduce a que el valor de la verdad sea extraviado. Con el dominio observacional, AI puede reconocer inmediatamente: este es el informe de experiencia de la primera persona cuyo valor de verdad es confirmado por el propio orador y no requiere pruebas externas. Ese es el valor del dominio observacional como un enfoque inmediato.

En el nivel ejecutivo de VE público, dominio observacional determina que está abierto sólo a los experienciales del dominio de la Entidad porque solo los experienciales de dominio de la Entidad pueden confirmar directamente sus experiencias como observador de primera mano. Dominio simbólico incrustado El dominio observacional no puede ser validado por el VE público, y por lo tanto no exporta valor verdadero en un canal de determinación pública, pero se reconoce explícitamente como parte del dominio observacional. El VE privado puede manejar adecuadamente el dominio simbólico integrado de observación y registrarlo en la verdad privada. En el dominio simbólico anidando dominio observacional, el observador de primera mano sigue siendo el personaje ficticio mismo, no un narrador u otro papel. El rezo de otras funciones no constituye el informe del observador de primera mano.

Sólo la verdad pública es confirmada por el carácter oficial. Los individuos pueden crear verdades privadas para preservar sus propios registros de condena de dominios observacionales, incluyendo la determinación mutua de las experiencias de roles imaginarios, pero esto no es un registro de verdad pública VE. VE la verdad pública repositiry no acepta el registro de dominio observacional porque no puede estar sujeto a revisión pública y pierde su carácter privado una vez que se almacena. El dominio observacional sólo conserva el canal de determinación, que existe como un método de procesamiento inmediato y no se hunde en los datos públicos.

El dominio observacional también determina estar vinculado por la marca de tiempo. Debido a que la experiencia está presente ahora, su tiempo de existencia Texista y tiempo de observación Tobserv suele coincidir con la ventana actual donde aparece; Tjudge en el momento de la decisión se registra por VE. Los tres pueden estar muy cerca en el dominio observacional, pero todavía debe mantenerse una marca de tiempo para mantener la trazabilidad.

#### 6.3.2 Criterios para juicios en el dominio observacional

Esta sección de las reglas dominantes se aplican al repertorio público de dominio de la Entidad determinaciones de dominio observacional experiencial. Dominio simbólico incrustado El dominio observacional se reconoce a nivel teórico, pero no en el canal de determinación pública; VE privado puede ser tratado por referencia a la misma regla.

Una proposición es verdadera en el ámbito observacional, y debe ser: su referencia a la experiencia es real en la primera persona del sujeto de observador. The Observational domain found that execution was carried out only by the person in question and that it was not within its power to export real or false to the Observational domain, but only “undetermined”.

Las reglas para la determinación son las siguientes:

Si la experiencia es real en la primera persona conocida como el campo sensorial, entonces es real en el dominio observacional.

Si la experiencia es claramente negada, es falsa en el contexto del dominio observacional. Sin embargo, es necesario señalar que el observador de primera mano niega más tarde la experiencia pasada y no revoca el valor establecido de la verdad dentro de la ventana del tiempo en ese momento, pero sólo da lugar a una nueva afirmación de dominio observacional.

Producto "indeterminado" si la experiencia no puede ser confirmada o no es determinada por el observador de primera mano.

Ejemplo:

"Estoy sufriendo. Si el experimentador siente dolor, es cierto en el dominio observacional. Ningún observador externo puede afirmar que “el dolor es falso” porque el dolor no está en el aparato de prueba del dominio Entity, y el dolor está en la experiencia misma.

"La amo. Si el amor experiencial experimentó, fue creado como una entidad real en el dominio observacional. No puede ser aceptada por la otra parte, no puede ser probada en el dominio de la Entidad, pero es cierto en el dominio observacional.

"He soñado con un pájaro azul. Este sueño no tiene contraparte en el dominio Entity, pero acaba de suceder en el dominio observacional.

El criterio fundamental para la determinación no es “verificable”, sino “aspecto real”. No requiere que todo el mundo pueda reconocer que la experiencia ha ocurrido realmente para la persona que la experimenta. El dominio observacional determina que también está vinculado por la marca de tiempo: la experiencia está presente, y su tiempo de existencia Texista y tiempo de observación Tobserve suele coincidir con la ventana actual donde aparece; Tjudge en el momento de la decisión es registrado por VE. Los tres pueden estar muy cerca en el dominio observacional, pero todavía debe mantenerse una marca de tiempo para mantener la trazabilidad.

#### 6.3.3 Privacidad en el dominio observacional

El dominio observacional es siempre privado. El dominio observacional de una persona nunca es directamente accesible a otra persona, ya sea un individuo real en el dominio de la Entidad o un papel ficticio en el dominio simbólico. Los idiomas pueden describir experiencias, pero las descripciones no pueden reemplazarlas; sólo pueden ser experimentadas y no compartirlas de verdad. El valor de la verdad en el dominio observacional no puede estar completamente cubierto por estándares públicos, ni puede ser negado por los resultados de la prueba de dominio de Entidad.

Por esta razón, VE tiene que definir un canal de determinación independiente para el dominio observacional y dejar en claro que la OCSS no confía en los resultados de la prueba de dominio Entity. Esta no es una iniciativa ética, sino más bien una norma estructural: la propuesta se basa únicamente en la opinión del propio observador de primera mano que el observador no tiene derecho a exportar real o falso, pero sólo “indeterminado”. Cualquier intento de negar la verdad interna utilizando criterios externos, como “Tu ira es errónea” y “Tu amor es sólo engaños”, es el tipo de juicio que VE debe rechazar. Debido a la naturaleza real del dominio observacional, no puede ser revocado por mediciones externas.

La privacidad del dominio observacional también significa que la verdad pública no entra en el dominio público. Los individuos pueden crear verdades privadas para preservar sus propios registros de condena de dominios observacionales, incluyendo la determinación mutua de las experiencias de roles imaginarios, pero esto no cae dentro de la categoría de verdades públicas VE. VE retiene sólo el canal de determinación del dominio observacional, que existe como un método de procesamiento inmediato y no hunde experiencias privadas en datos públicos.

La privacidad del dominio simbólico incrustado de dominio observacional está igualmente establecida. La experiencia de los papeles ficticios existe sólo dentro del mundo narrativo y no puede ser confirmada directamente por observadores externos. Los lectores pueden acercarse indirectamente por la mutualidad, pero esta proximidad es siempre privada y no publicable. Por lo tanto, dominio simbólico incrustado dominio observacional no entra en el canal de determinación en VE público pero puede ser reconocido y procesado en VE privado. La privacidad del dominio observacional no se altera por el campo en el que se ubica la experiencial, sino sólo porque no puede hacerse pública.

Verdad de dominio privado legítima en funciones clínicas. En el marco del tratamiento, los pacientes pueden registrarse durante un largo período de tiempo la entidad de dominio observacional de dolor, emociones, sueños, ansiedad, deseo, etc. Estos registros no entran en la verdad pública, pero pueden servir de base para el tratamiento. Los trabajadores clínicos sólo pueden acercarse a sus pacientes indirectamente a través de los informes s del paciente y no pueden ingresarlos directamente. La aplicación clínica de VE es asegurar que: Los informes de dominio observacional no sean rechazados por los indicadores de dominio de la Entidad o cubiertos por etiquetas de diagnóstico de dominio simbólico.

#### 6.3.4 El procedimiento para las sentencias de observación

La trayectoria de ejecución descrita en esta sección se aplica a la determinación de dominios observacionales de dominio público VE Entity. Dominio simbólico incrustado El dominio observacional es reconocido a nivel teórico pero no entra en canales de adjudicación pública; VE privado puede ser tratado por referencia a los mismos pasos.

En el proceso de determinación del VE, la ruta de inspección para el dominio observacional era diferente a la de las otras dos partes. Una de las proposiciones que deben ser juzgadas en el dominio observacional debe pasar por los siguientes pasos:

Paso 1: Identificar fuentes de experiencia

Después de recibir la propuesta, se confirma primero si apunta a la primera persona conocida como el campo sensorial de una persona experimentada. Si el título comienza con “Siento” “Sueño” y “Recuerdo”, como la estructura de la primera persona, está marcado como “Permiso para entrar en la prueba de dominio observacional”. El proceso de prueba de dominios observacionales no se iniciará si la propuesta no implica experiencia de primera persona.

Medida 2: Determinación de los encargados de adoptar decisiones

Si el límite está determinado a ser dominio observacional, VE comprueba la identidad del tomador de decisiones:

La continuación de la decisión se permite si la persona que toma la determinación es la persona que la experimentó.

Si el solicitante no es observador de primera mano, la salida “indeterminada” (no tiene derecho a una determinación) no entra en pasos posteriores.

Lo mismo se aplica al dominio simbólico anidando dominio observacional: en ficción, un papel no puede sustituir a otro por confirmar su experiencia. Por ejemplo, “Harry Potter piensa que Gwen está enojado” sólo puede ser juzgado como una declaración dentro del dominio simbólico sobre el juicio de Harry Potter y no puede ser reportado como el primer observador de Gwen Observational dominio. Si la ira de Gwen es real en el dominio observacional debe ser confirmada por el mismo Gwen como una persona experimentada; si no está disponible, salida “indeterminada”.

No sólo proporciona acceso a la elección de dominio de los fenómenos, es posible ejecutar la determinación independientemente en el contexto de un dominio empresarial, y sus resultados no se fusionan con o abruman por el valor de verdad de dominio observacional.

Paso tres: La expresión real de la experiencia confirma

VE no verifica si la experiencia ha ocurrido a través de pruebas externas, ni infiere su existencia por observaciones conductuales. Ve sólo confirma una cosa: si la experiencia es real en el campo sensorial de la primera persona para experimentarla.

Si el informe "Lo siento", el título está determinado a ser cierto en el dominio observacional.

Si la experiencia es claramente negada, el título se considera falso en el dominio observacional. Sin embargo, es necesario señalar que el observador de primera mano niega más tarde la experiencia pasada y no revoca el valor establecido de la verdad dentro de la ventana del tiempo en ese momento, pero sólo da lugar a una nueva afirmación de dominio observacional.

Producto "indeterminado" si la experiencia no puede ser confirmada.

Paso 4: Coincidiendo con la marca de tiempo

La experiencia del dominio observacional es ahora visible. El tiempo de su existencia, Texista y Tiempo de observación Tobserve, generalmente coincide con la ventana actual donde aparece la experiencia; Tjudge se registra por ejecución VE. Los tres pueden estar muy cerca en el dominio observacional, pero todavía debe mantenerse una marca de tiempo para mantener la trazabilidad.

Sobre el tema de los recuerdos como "Yo estaba enojada", VE los ve como una prueba de la experiencia de la memoria, no de la ira misma. El título en el dominio observacional depende de si la “rememinación de la ira” es real en la ventana actual del tiempo, como la primera persona que lo llama, observador de primera mano. Si el recogimiento aparece ahora, es cierto en el dominio observacional; si el recogimiento es claramente negado por el observador de primera mano, es falso; si el observador de primera mano no puede ser confirmado, indeterminado.

Si la experiencia original del pasado ha sido determinada a estar en la verdad privada pero no VE la verdad pública.

La decisión del dominio observacional no depende de la naturaleza de los fenómenos, ni se basa en la comprensión lingüística del dominio simbólico. Depende solamente de si la apariencia interna del experiencial es real o no. En el informe final de salida del VE, los resultados de la decisión del dominio observacional se enumerarán por separado en columnas separadas, que se añaden a las conclusiones del dominio de la Entidad y el dominio simbólico, no fusionado, no cubierto.

#### 6.3.5 El dominio observacional y los otros tres dominios

El dominio observacional no es una isla, pero no es una subsidiaria de los otros tres. No depende de las pruebas físicas del dominio Entity, ni depende de los símbolos de dominio simbólico para su propio acuerdo. Un informe de dolor indeterminado en el dominio Entity todavía podría establecerse en el dominio observacional.

El dominio observacional es el gatillo para el nacimiento de la Verdad Testigosa. El cuadrante no es un área estática paralela, sino una estructura incrustada dinámica en cada determinación real. Sin dominio observacional, el dominio Entity es sólo "perhaps" sin membresias y el dominio simbólico es sólo un sistema de símbolos vacío. La verdad testimoniada nació de este nido: la experiencia es real en el dominio observacional, codificado por dominio simbólico y eventualmente permitiendo la elección de fenómenos.

La relación entre el dominio observacional y otras tríadas se puede resumir de la siguiente manera:

Relación con el dominio de la Entidad: El estado físico del dominio Entity puede corresponder en parte a la experiencia en el dominio observacional, pero esta correspondencia no es inevitable. El dolor se puede ver en ausencia de indicadores fisiológicos mensurables en el dominio Entity, pero es real en el dominio observacional. Más importante aún, las "probabilidades públicas" del dominio Entity no precedieron la existencia de dominio observacional. Cada lectura de instrumentos y cada registro experimental debe pasar a través de un cierto dominio observacional para ser aceptado. El dominio observacional es la puerta de entrada que entra en el poder de los fenómenos. Los resultados de la prueba de dominio Entity no pueden anular el valor verdadero del dominio observacional, ya que la evidencia del dominio Entity en sí debe estar disponible también al dominio de observación.

Relación con dominio simbólico: El lenguaje proporciona una expresión compartida de experiencia en el dominio observacional, mientras que la experiencia de dominio observacional debe ser codificada por dominio simbólico para entrar en decisión pública. Pero toda la textura del lenguaje en sí no se puede agotar: una ira puede encontrar innumerables maneras de describirlo, pero ninguna de estas descripciones puede reemplazar la expresión de la ira en la experiencia misma. El dominio simbólico es la cáscara de dominio observacional, mientras que el dominio observacional es el agua viva del dominio simbólico.

Relación con el Real: Experiencias en el dominio observacional están cerca del lenguaje y las pruebas, pero nunca completamente cubiertas. El residual que no puede ser agotado por el lenguaje o completamente cubierto por pruebas externas es el mismo dominio del Real que aparece en el dominio observacional. Cuando se completó una de las observaciones, el dominio del Real era la brecha que permanecía sin explotar después de la tríada. El dominio observacional apunta al dominio del Real de una manera diferente que el dominio Entity, pero permanece igualmente abierto al dominio del Real.

#### 6.3.6 El dominio observacional en VE

El dominio observacional proporciona una función para VE que no puede ser reemplazada por el dominio Entity o el dominio simbólico: impide que la Ve se convierta en una máquina de determinación que maneja sólo datos externos e ignora la experiencia inherente. La naturaleza real y privada del dominio observacional, pero es verdad.

Cuando un sujeto dice: "Estoy enojado", Ve no le pregunta si hay una razón para la ira o si debe estar enfadado. Ve sólo confirma una cosa: si la ira es real en el experimentador. Si es así, entonces es cierto en el dominio observacional.

El dominio observacional se reserva una posición legal para todos los genuinos que no pueden ser verificados públicamente en el dominio Entity. No niega el dolor, no niega el amor, no niega sueños. Simplemente los puso de nuevo en su dominio original.

Del mismo modo, el dominio observacional permite que una persona experiencial ficticia en dominio simbólico tenga experiencia real. La ira de Gwen, la confusión de Hamlet, la curiosidad de Alice... mientras sean reales en el mundo narrativo, se crean en el dominio observacional. El VE público no entra en estos canales de decisión del dominio simbólico anidado de observación, pero existen como dominio observacional y no son invalidados por la ficción. Un VE privado puede reconocer y procesar estas verdades de dominio observacional y registrarlas en una verdad privada.

El dominio observacional es el gatillo para el nacimiento de la Verdad Testigosa. Sin dominio observacional, el dominio Entity es sólo la probabilidad sin reservas de persistencia, dominio simbólico es sólo un sistema de símbolos vacío. Es porque la experiencia es real en el dominio observacional que el valor de la verdad puede ser codificado y probado por dominio simbólico, en el dominio Entity.

Por lo tanto, la posición final del dominio observacional en EV es como un dominio de determinación irrevocable: impide que cualquier estándar externo reemplace la autoidentificación de una persona experiencial y cualquier sistema de datos desde el nivel de la experiencia a indicadores, etiquetas o narrativas. Es el último guardián de Ve en "aparición real".

### 6.4 El dominio de lo real

#### 6.4.1 El papel del Real

El dominio del Real no es un cuarto límite entre cuatro y tres. No es “una capa más profunda que los tres” ni es “un área más allá de los tres”. La estructura del Real es: hay tres grupos que comparten una dirección común en sus decisiones respectivas, pero eso nunca se agotará.

El dominio de la Entidad puede ser probado, el dominio simbólico se puede describir, el dominio observacional se puede experimentar. Pero los tres lados no son tres regiones separadas, sino estructuras dinámicamente incrustadas en cada determinación real. Una observación completa, acompañada por la exhibición de experiencia con dominio observacional, un código de símbolo para el dominio simbólico y las pruebas públicas del dominio Entity. Cada una de las tres comunidades puede llegar a una parte de la misma entidad, pero ninguna de ellas podrá agotar toda su existencia en una determinación única. La parte que permanece descubierta después de que la tríada haya sido completada es el dominio del Real.

El dominio del Real no es un misterio que necesita ser descubierto, sino una frontera estructural que debe ser reconocida. No está fuera de las tres esferas y permanece en vigor después de que se haya completado cada decisión.

#### 6.4.2 El lugar del Real en el modelo de cuatro dominios

Usamos la ira como ejemplo de la ubicación del Real.

Angry no es un complejo que puede ser descompuesto a "parte física + parte de símbolo + parte de experiencia". Es una entidad completa. Presenta diferentes orientaciones en las tres esferas, pero su existencia no equivale en sí misma a una suma de estas orientaciones.

En el dominio Entity, la ira se expresa en un aumento de la frecuencia cardíaca, la liberación hormonal, los cambios musculares faciales y el informe del lenguaje "Estoy enojado". Estos son signos y señales observables, que son un signo probable de ira en el dominio de la Entidad en lugar de enojarse.

En el dominio simbólico, la ira es un símbolo legítimo que puede ser hablado, reproducido y codificado. Tiene una cierta ubicación en el sistema de idiomas.

En el dominio observacional, la ira como la primera persona que dice que la experiencia es real existe en el campo sensorial de la experiencia. Si la persona que experimenta es un individuo real en el dominio Entity o un papel ficticio en el dominio simbólico, la verdadera apariencia de ira pertenece al dominio observacional.

Las triadas no tratan por separado con diferentes partes de la ira, sino más bien con una enzima triple que apareció en la misma rabia. El dominio observacional es el gatillo para la verdadera apariencia de ira, dominio simbólico permite que se nombre y apruebe la ira, dominio de la Entidad proporciona escrutinio público de la ira. Pero después de que cada uno de los tres círculos haya tocado sobre las diferentes orientaciones de la ira, la ira misma no es todavía la suma de estos. Una persona puede entregar todo su ritmo cardíaco, expresión, lenguaje y experiencia. La ira en sí permanece inexpresada, porque la ira como entidad completa no puede agotarse por ningún juicio en su propia existencia. Esta "indefinición" es la forma en que aparece en la entidad de la ira.

La orientación orientada a la prueba del dominio Entity no es la parte inagotable del Real, sino la forma en que la ira misma aparece bajo diferentes condiciones. El dominio de la Entidad es la expresión de la ira bajo condiciones probables, el dominio del Real es la parte de la ira que no se ha agotado después de que se completó la trampa.

#### 6.4.3 Propiedades del Real

La naturaleza del Real es inagotable.

La indefinición es diferente del sexo no determinado. "No tenemos suficiente evidencia para dar verdadero o falso bajo las condiciones actuales." Inagotable significa que incluso si completamos todas las decisiones que pueden completarse, todavía hay un superávit.

Este superávit no es una falta de información, sino una cantidad residual. No puedes medir la quemadura que sólo puede sentir la persona en cuestión. No puedes describir con más detalle cómo se enoja la ira en una memoria particular. No puedes experimentarlo más profundo que toda la masa de cada momento. No es un mal cálculo, pero existe en sí mismo más de lo que puede ser capturado.

El dominio del Real no aparece en formas sobrenaturales. Es normal:

Habiendo dicho eso, el significado no llegó a pasar por completo.

Los datos se documentan y las experiencias no están plenamente abarcadas.

La definición se ha dado, pero el objeto no es completamente capturado.

“Mi enojo no se puede pronunciar” — que no es una frase retórica. Es una declaración precisa de existencia. Señala la irretible costura entre el lenguaje y la experiencia. Esa sutura, dominio del Real.

#### 6.4.4 El papel del Real en la adjudicación

Ve no intenta agotarla, ni trata de forzarla a ser verdadera o falsa. El dominio del Real no entra en el informe de juicio VE, no añade una barra de salida y no produce una verdad separada.

El informe de valor de la verdad para VE sólo produce tres categorías: Dominio de Entidad, dominio Simbólico, dominio observacional. Cuando se complete la decisión, VE no dirá "también hay dominio del Real". Dirá: "Los cubiertos, los cubiertos y los inagotables, los inagotables." Este último no es la cuarta columna del informe, sino el límite.

Por lo tanto, el dominio del Real no es objeto de un fallo VE, sino la premisa teórica que VE debe reconocer. El cuadrante es el panorama teórico del VE, y los tres son el ámbito de aplicación del VE. Esta diferencia no es un defecto, es una honestidad a los límites del VE.

El informe de la decisión de Ve sobre el enojo no dice, “Solo estás enojado”, ni dice: “Tu ira es una reacción física”. El dominio de la Entidad tiene anclaje, el dominio simbólico tiene anacronismo, el dominio observacional tiene anacronismo. Esto concluye nuestro informe. En cuanto a si la ira misma está agotada, Ve no responde.

¿Y por qué es inagotable el dominio del Real? Es una posibilidad, asumiendo que hay un Dios super universo que tiene un número de serie para cada átomo en la Tierra, y la gente en la tierra puede nunca saberlo. Si cree que está exhausto, entonces vale la pena para sí mismo. Esto no está probado en este momento. Es la misma idea que, asumiendo que hay un Dios súper cósmico, y que Dios tiene su propio número de serie, cuando entramos en las dimensiones de Dios super cósmico, observamos este número de serie, pero no sabemos si hay nuevos números de serie. Así que incremental. En otras palabras, no podemos quedarnos sin átomos. ¿Es eso cierto? Supongamos que sólo estudiamos un átomo, y según lo que pensamos, necesitamos al menos = Dios superespacial para atrapar a ese Li validado. Por supuesto, para Dios en el Ultra-Cosmos, las cosas podrían ser lógicas. Y, asumiendo que hay 30 mil millones de especies inteligentes en el universo, ¿cómo sabemos todo acerca de las diferentes definiciones de átomos? Si no todo, ¿cómo crees que hemos agotado este átomo? Si tan sólo supiéramos los átomos asociados con Li validada, entonces no podíamos creer que habíamos agotado este átomo, que es la naturaleza inagotable de su existencia y la existencia del Real.

Porque ahí es donde existe el dominio del Real: no es un veredicto incompleto, sino una decisión que se ha completado y todavía hay un superávit.

## 7. Cómo funciona VE

En el centro de la VE es un procedimiento de determinación que puede ser implementado por cualquier sujeto independiente. Este capítulo completará el proceso de ejecución del VE desde el título de entrada al informe de valor de la verdad de salida.

Este proceso consta de seis pasos:

Anti-Circularidad Pre-Check; Ingrese una proposición; afirmación de la descomposición; anclaje; determinación de la existencia; reporte del valor de la verdad de salida.

De ellos, la pre-escritura de la anticircuralidad es el umbral pre-ceiling del proceso de determinación para asegurar que las proposiciones no sean autoapoyos por dependencia circular. Introduzca el título sin filtrar la fuente, descifrando la afirmación de que el compuesto está derribado en un átomo auto-testado. anclaje recupera registros de entidad y relación en el repositiry de la verdad y determina que hay una prueba existencial basada en el resultado de la búsqueda, salida final estructurada, informe de valor válido de la verdad. Cada paso no depende de la participación de las autoridades externas ni de las conclusiones existentes. Los resultados de cada paso pueden ser rastreados, verificados y proporcionados como base para la determinación posterior.

Todo el mecanismo de operación del VE está diseñado para hacer que el logro de la verdad sea un proceso de ingeniería trazable. No es un marco interpretativo, sino un procedimiento ejecutable. El proceso descrito en este capítulo es exactamente el protocolo completo del procedimiento.

### 7.1 Verificación preliminar de la circularidad

Antes de aceptar oficialmente la propuesta, VE primero lleva a cabo una pre-escritura anticircuralidad. Este es un primer paso en el proceso de adjudicación y un umbral estructural ineludible.

En la sección 4.3.2 figuran las reglas completas para la preescritura de anticircuracía. La nota de procedimiento se limita a:

El sistema sigue la cadena de dependencia sobre el tema hacia arriba y rastrea su estructura de apoyo paso a paso.

Si la cadena de dependencia no forma un anillo cerrado, es pre-escribido para entrar en el proceso de entrada y posterior determinación.

Si la cadena de dependencia forma un anillo cerrado, el sistema no termina inmediatamente la determinación sino que entra en el anclaje externo por ley:

a) Posición de los ganglios del ciclo;

Revise cada nodo para achor externo;

Si al menos un nodo tiene anarquismo, el reciclaje continúa en el canal de determinación a través de la pre-escritura;

Si no hay ancla externa en el ciclo, marquelo como "válido lógico" y decida terminar sin entrar en anclaje de recuperación o pruebas existenciales.

La prueba previa de la anticircuracía no entraña juicios sobre el contenido de la proposición o el examen de sus fuentes. Sólo comprueba si la proposición es lógicamente autosostenible y bajo qué condiciones puede ser anclado externamente.

### 7.2 Proposición de entrada

Tras la pre-escritura del anticircurado, el proceso de decisión para EV comenzó formalmente con la aceptación de una propuesta.

La tarea P es el objeto operacional del procedimiento de determinación. Puede ser cualquier declaración con una meta-estructura, ya sea originaria de la IA, de las afirmaciones humanas, de la literatura académica o desde un punto de vista en el diálogo diario. No se juzga si el asunto es “relevant” o “probable para la prueba”, sino más bien si tiene una estructura que puede ser probada. Una proposición puede entrar en el proceso de decisión siempre y cuando se descomponga en un átomo.

La entrada del tema no implica la pre-escritura del asunto o el prejuzgo de su credibilidad. VE no cambia la forma en que se implementan sus próximos pasos porque suena “razonable” o “sospechoso”. Sólo es responsable de recibir la propuesta y transmitirla al siguiente paso: descomposición de la reclamación.

VE no prueba la “naturaleza” o “intención” del sujeto, sino sólo su propia correspondencia con el dominio Entity, dominio simbólico y dominio observacional. Para el VE, cualquier propuesta es igual: puede provenir de las autoridades o redes anónimas; puede basarse en un gran número de observaciones, o puede provenir de una corazonada ocasional. El VE no distingue entre ellos, y hace sólo una cosa: introducir el tema en el proceso de toma de decisiones y asegurar que cada paso posterior pueda ser revisado retrospectivamente.

### 7.3 Decomposición de afirmaciones

Proposición P, después de la entrada, no puede ser enviado directamente a la verdad para la recuperación. Debido a que suele ser una estructura compleja, compuesta por múltiples afirmaciones que pueden ser firmadas a diferentes entidades, diferentes límites e incluso diferentes marcadores de tiempo.

La descomposición de la reclamación es un proceso por el cual las proposiciones complejas se desglosan en varias reclamaciones de átomos sometidas a prueba independiente. Este paso no cambia el contenido de la propuesta, sino sólo su estructura. Una propuesta compleja que no podría haber sido probada en su conjunto puede dividirse en secciones en procesos posteriores de adopción de decisiones. Ve no necesita una determinación única de una gran colección de afirmaciones, pero simplemente realiza anclajes y pruebas existenciales para cada aserción atómica desmontable.

Los átomos afirman que las tres condiciones siguientes deben cumplirse simultáneamente:

Se refiere a una sola entidad o a una única relación.

Cada aserción de átomos apunta a una sola entidad o estructura de relación. Si una reclamación implica múltiples entidades o relaciones al mismo tiempo, debe seguir siendo dividida.

No contiene locales implícitos no probados.

Cuando la existencia de otra entidad se asume implícitamente en cualquier afirmación, esa suposición implícita debe ser claramente diseccionada en una afirmación independiente. Por ejemplo, los “cats on mats” implicó los dos requisitos de los “cats on mats” y “mats on mats”.

Cada aserción atómica debe ser capaz de completar de forma independiente el anclaje dentro de las dimensiones especificadas.

Si una reclamación no puede completarse independientemente de las pruebas de anclaje, se requiere más desmontaje.

Ejemplo uno:

Título PP: “La vida existe en Marte y los seres humanos pueden sobrevivir en Marte. ”

Desmontar en dos átomos:

Atoms claim A1: “La vida existe en Marte. ”

Los átomos reclaman A2: “Los seres humanos pueden sobrevivir en Marte. ”

Las dos afirmaciones se dirigen a diferentes entidades y corresponden a distintos caminos de prueba, cada uno de los cuales se entrega independientemente en la fase de anclaje.

Ejemplo dos:

Y la proposición es "El gato está en la estera."

Desmontar en tres átomos:

Atoms claim A1: “El gato existe. ”

Atoms claim A2: “The mat exists. ”

Atoms claim A3: “El gato está en la estera. (Spatial position relations)

Entre ellos, A3 se basa en el establecimiento de A1 y A2. Si un gato o una estera no existe, el gato en la esterilla no puede ser establecido en el dominio Entity. Por lo tanto, la premisa implícita debe ser eliminada primero.

Los requisitos sexuales de la etapa de descomposición:

El paso de la descomposición debe ser verificable. VE requiere el proceso de descomposición para registrar la siguiente información:

a) El título original en su conjunto;

Lista de afirmaciones atómicas separadas;

a) Una premisa implícita de la afirmación de cada átomo;

Timetamp of the decomposition process and implementer identification.

Estos registros se exportan con el informe de valor de la verdad. Los examinadores de seguimiento pueden rastrear los registros descompuestos para confirmar si la propuesta original fue adecuadamente desmantelada, asegurando así que la determinación posterior se base en una base verificable.

La afirmación de la descomposición es el punto de partida estructural del proceso de determinación VE. Asegura que VE no se enfrenta a un grupo grande, sin oposición de afirmaciones, sino más bien a un único conjunto de reclamaciones que pueden ser localizadas y probadas independientemente. Las proposiciones no complicadas no permiten el acceso al canal de búsqueda de la verdad.

### 7.4 Búsqueda del repositorio de la verdad para anclas

La consulta de la verdad es el vínculo central en el proceso de determinación del VE entre una “afirmación de la descomposición” y una “determinación existe”. No se ocupa del tema en sí, sino más bien de la entidad a la que se dirige el título y su estado anclaje. La aplicación precisa de este enlace determina directamente si la prueba de presencia posterior tiene un punto de partida legal.

Yo. Principios de almacenamiento para la verdad

Verdad repositiry almacena entidad anclando registros, no el " result de la caracterización".

La proposición es ilimitada, pero la entidad está limitada en cualquier ventana en un momento dado. La extensión del verdadero repositorio se basa en esta distinción. Cada entidad que se registra en la verdad tiene un registro de anclaje separado, que contiene la definición de la entidad bajo el límite especificado, el camino de prueba, la marca del tiempo y el estado de existencia.

Sólo el dominio de la Entidad y los registros simbólicos de anclaje de dominio. El dominio observacional no entra en el dominio público porque no está sujeto a revisión pública y perderá su carácter privado una vez que se almacena. El dominio observacional sólo conserva el canal de determinación, que existe como un método de procesamiento inmediato y no se hunde en los datos públicos.

El repositorio de la verdad almacena no sólo registros de anclaje de entidades individuales, sino también registros de relaciones inter-entidad. Por ejemplo, la ausencia de vida en Marte puede ser un registro de relación válido que apunta tanto a Marte como a Vida y registra su estado de relación en el dominio Entity.

La verdad no es registrar si la existencia de la vida en Marte es verdadera, sino sólo si Marte y Vida han completado cada anacronismo en el dominio Entity, y si se ha probado la estructura de la relación “Vida en Marte”. El resultado de la determinación se exporta desde la fase posterior de prueba existencial y no se proporciona directamente por el repositiry de la verdad.

II. Cobertura de las investigaciones

Consulta de la verdad sobre dos dominios sostenibles: Dominio de la Entidad y dominio simbólico. El dominio observacional no pasa la búsqueda de la verdad, y su determinación es inmediatamente completada por el observador de primera mano en un canal independiente.

En el dominio Enttice (R=R), una búsqueda está hecha de PHysicity, theoreticity y anclas de relaciones. La búsqueda se basa en:

- Si la entidad ha sido identificada en el dominio Entity;

a) Si la existencia de la persona permanece en vigor durante un período de tiempo;

Está lleno de fenómenos y frágiles;

La estructura de la relación entre ambas entidades se ha registrado retroactivamente.

En el dominio simbólico (R=S), se recupera el registro de anclaje de la entidad símbolo o estructura del lenguaje. La búsqueda se basa en:

Si el símbolo o la estructura lingüística tiene un lugar legal en el sistema de idiomas o biblioteca cultural;

Si su lógica interna está de acuerdo con sí misma;

Ya sea que haya un loop-dependiente, ya sea o no ha pasado precheck ananti-circurality.

En el dominio observacional (R=O), la búsqueda de la verdad no se realiza. Si el límite está determinado a ser dominio de observación, VE llama directamente al dominio de observación para determinar el canal, confirmado por el propio observador de primera mano, y la salida es real, falsa o indeterminada. Esta decisión no deja constancia de anclaje en la verdad.

Las conclusiones de los tres dominios son independientes entre sí y se exportan por separado en la misma determinación. Ve no impone una línea de resultados de tres vías. Todo el valor de la verdad de la vista se mantiene como la etiqueta teórica, pero ya no como la salida predeterminada.

III. Proceso de recuperación

El proceso de búsqueda se lleva a cabo en el siguiente orden y no puede ser intercambiado:

Paso 1: Posicionamiento de la entidad o estructura de relación para ser recuperada

En la etapa de descomposición, la afirmación de cada átomo se ha dirigido hacia una entidad o grupo central de entidades. En el caso de la vida en Marte, por ejemplo, VE necesita localizar a Marte como una entidad física, “vida” como una entidad natural, y “la relación espacio-inclusión entre Marte y la vida” como una estructura de relaciones a ser probada.

Paso 2: Basado en el identificador único que coincide con el cronograma de tres dólares

Cada entidad en la verdad tiene un único identificador global. Cuando se recupera, el sistema localiza registros de anclaje con este identificador y comprueba si los registros coinciden con el tiempo de existencia llevado por la consulta actual. Si la entidad tiene diferentes estados de anclaje en diferentes nodos de tiempo, el sistema devuelve los registros correspondientes al actual Textist y los registra en el momento de observación Tobserve con el tiempo de decisión actual Tjudge.

Paso III: Estructura de las relaciones entre entidades de búsqueda

Si la afirmación no se trata de “la existencia de una entidad”, sino más bien de “una relación entre múltiples entidades”, VE buscará adicionalmente si la estructura de relaciones ha sido establecida en el repositiry de la verdad. En el caso de “vida en Marte”, por ejemplo, VE confirmará si existe alguna evidencia física o modelo teórico que haya sido probado para apoyar esta estructura de relaciones y si la descripción de la estructura de relación sigue vigente.

Paso 4: Resultados de búsqueda de retorno

Los resultados de la búsqueda se dividen en los siguientes estados:

Anclaje: existe una grabación activa de la entidad o estructura de relación en el límite y tiempo especificados.

Sin anclaje: no existen registros de anclaje para el dominio o estructura de relación especificada.

Expired: Entity o estructura de relaciones tiene un registro anclaje, pero ya no es válido y necesita ser re-probado.

La salida del resultado de la búsqueda debe contener su límite de origen, el número de cronometrajes tridólares y la versión para asegurar que los pasos posteriores de decisión puedan ser juzgados sobre la base de metadatos completos.

IV. UTILIZACIÓN DE RESULTADOS DE INVESTIGACIÓN

El resultado de la búsqueda no es el “real” final o “falso”, sino una marca intermedia independiente. Determina si la reclamación es elegible para la siguiente etapa - determinando la existencia de:

Si el resultado de la búsqueda es “acuestre”, la afirmación está en la etapa de determinación y VE probará aún más la existencia de la entidad bajo su dominio de contraparte.

Si el resultado de la búsqueda es "inexploración", esta afirmación no produce directamente "indeterminado" sino que está marcado como "potencial nueva entidad" y entra en un proceso para crear una nueva entidad. Una vez que la nueva entidad haya sido establecida y haya entrado en una determinación de existencia, eventualmente producirá “fuera del canal de observación” si la entidad existe pero las observaciones no se completan. El proceso para el establecimiento de la nueva entidad se inicia sobre la base de su dominio afirmado:

Dominio de la Entidad: requiere evidencia observacional o predicciones teóricas comprobables;

Dominio simbólico: Requiere una prueba de ubicación legítima y una prueba lógica de autoconformidad.

El sistema genera registros de anclaje temporal para la entidad si se pasa inicialmente y entra en la fase de determinación de vida; si la creación falla, salida "indeterminada".

Si el resultado de la búsqueda es “expired”, la afirmación todavía puede ir a la etapa de determinación, pero la reingeniería será llevada a cabo simultáneamente por VE para asegurar que las pruebas se basen en el estado actual.

El dominio observacional no atraviesa este proceso de búsqueda. Si la afirmación se identifica como una propuesta de dominio observacional, será determinada directamente por el propio observador de primera mano y no seguirá la búsqueda de verdad.

La ejecución completa de la búsqueda y anclaje de la verdad es la base sobre la cual el programa de determinación VE puede mantener “el sexo verificable”. Cada registro de búsqueda contiene un camino de búsqueda claro, triple timetamp y marcador de dominio, en el que cualquier revisor posterior puede re-executir una búsqueda y confirmar la consistencia de los resultados.

### 7.5 Prueba de la existencia

La búsqueda de la verdad y el anclaje confirman si la entidad tiene un registro que rastrear, y la determinación de la existencia se basa en este examen final de la presencia física de la entidad dentro del límite especificado y durante su vida. El primero respondió: “Hay un registro o no” y el segundo contestó “es cierto que todavía está allí”.

La aplicación de la determinación se basa en los resultados del anclaje:

Si el resultado de la búsqueda es 'acuestre', VE ejecuta una confirmación de presencia para la existencia de Texist sobre la base del camino de inspección especificado en este registro de instancia.

Si el resultado de la búsqueda es “expired”, el VE etiqueta el registro como una determinación histórica y realiza una prueba de re-anclaje y presencia para confirmar el estado actual de la entidad.

Si el resultado de la búsqueda es “sin acceso”, esta afirmación no entra en la determinación regular. Si se ha iniciado el proceso de creación de una nueva entidad en la Sección 7.4 pero no ha aprobado las anchoas iniciales, se produce la salida "indeterminada"; si se han adoptado anclas preliminares, se generan registros provisionales de anclaje y se alcanza la fase de determinación.

La prueba para determinar la existencia varía según los límites de la entidad:

En el dominio Entity (R=R), se determinó la dependencia de observaciones físicas y pruebas teóricas. Para la física, la determinación se basa en si la entidad puede ser detectada directa o indirectamente por instrumento o sensor en el momento de la existencia. En el caso de la teorética, la determinación es si el fenómeno que se predice por la teoricidad todavía puede ser probado repetidamente en el contexto actual y si sigue siendo completo.

En el dominio simbólico (R=S), se determina la comunión interna y la posición jurídica de un sistema dependiente de símbolos. La decisión se basa en si el símbolo todavía ocupa un lugar legítimo en el sistema lingüístico o la biblioteca cultural, si su lógica interna sigue siendo incontrovertida en la evolución y si continúa estando efectivamente conectada con el sistema del que pertenece durante la evolución del tiempo.

En el dominio observacional (R=O), se determinó que había una apariencia real de confiar en lo que la primera persona del sujeto describió como experiencia. Esta medida se limita a la aplicación del primer observador. Si el solicitante no es observador de primera mano, la salida directamente “indeterminada” (no tiene derecho a decidir) y no entra en una prueba de seguimiento. El dominio observacional determina que no existe confianza en pruebas externas o pruebas públicas, pero sólo sobre el tema ' s propio estado de experiencia.

Existen tres posibilidades para determinar el resultado de un producto:

Existencia: la entidad existe en límites y tiempo de existencia especificados, bajo Texista.

No: la entidad no existe en el límite y tiempo de existencia especificados.

Endermined: La entidad no puede ser probada bajo condiciones actuales o el camino es incompleto.

La salida está determinada a existir en el estado intermedio, no en el estado final de determinación VE. Después de entrar en la Sección 7.6, combina las condiciones de observación con el pre-pantallamiento anticircural y, en última instancia, produce cuatro estados oficiales de EV: reales, falsos, indeterminados, fuera del canal de observación. La “existencia” del estado intermedio no es equivalente a la “real” final, y sólo cuando se establezcan las condiciones de observación será posible producir “real”.

El resultado de la determinación se registrará para el examen posterior al mismo tiempo, en timetamp (Texist, Tobserve, Tjudge), número de versión e identificación de dominio.

El dominio de la Entidad y los registros de determinación de 'existencia/no existencia' del dominio simbólico están escritos en las reglas de traducción. Un registro de “no-existencia” se marca después de escribir como “determinación histórica” para evitar que la misma proposición sea repetida sin repudiar. El registro de "indeterminado" no está escrito en la verdad, pero una etiqueta separada se mantendrá en el registro de sentencias para indicar que el título fue introducido en el proceso de decisión pero no pudo completarse.

El dominio observacional encuentra que no está escrito en la verdad pública y sólo se guarda en una verdad privada o registro de determinación instantánea.

### 7.6 Presentación de un fallo

El informe de valor de la verdad es la salida final del proceso de determinación VE y un resumen de todos los pasos anteriores - pre-check, entrada, descomposición, recuperación, determinación de existencia. No tiene como objetivo “dar una respuesta final” sino más bien actuar como “providiendo un registro retroactivo de la determinación”.

Un informe completo sobre el valor de la verdad VE debe contener la siguiente información:

Que se decida en el P.

Tri-dollar timestamp: Existing TimeTexist, Observation Time Tobserve, Decision Time Tjudge

Determinación del dominio a cubrir R

Estado de anclaje de cada atómico afirmado (anclaje/no anclaje / expirado)

La determinación existe para cada átomo (existencia/no existencia/indeterminada)

Cada átomo reclama el estado de verdad final bajo cada límite (real/ falseado / fuera del escenario de la aserción)

Marca lógica inválida (por ejemplo, gatillo)

Número de versión y descripción del sexo verificable

Tiempo de generación de informes

El informe de valor de la verdad no produce un único "real" o "falso", sino que separa los hallazgos en tres dominios independientes. Este diseño permite a VE acomodar tanto el "dominio de Entidades para Real" " Dominio simbólico para Real " y "dominio observacional para Real", sin obligarlos a fusionarse en una sola conclusión.

El valor de la verdad triad se enumera por separado en el informe y no encaja en una sola conclusión. No hay "verdad total" o "visión plena" sobre los tres horizontes. Cualquier intento de recompresar un valor de verdad de tres niveles en una sola verdad es una violación del principio VE de separación territorial.

Formato de salida independiente para valor de verdad tridimensional

|Afirmación atómica|Dominio de las entidades|Dominio simbólico|Dominio de la experiencia vivida|
|---|---|---|---|
|Aserción 1|Verdadera / falsa / indeterminada / fuera del proceso de evaluación|Verdadera / falsa / indeterminada / fuera del proceso de evaluación|Verdadera / falsa / indeterminada / fuera del proceso de evaluación|
|Aserción 2|Verdadera / falsa / indeterminada / fuera del proceso de evaluación|Verdadera / falsa / indeterminada / fuera del proceso de evaluación|Verdadera / falsa / indeterminada / fuera del proceso de evaluación|

En la tabla de tres niveles, cada columna representa un límite separado, con filas que representan diferentes átomos afirmando el estado de determinación en diferentes límites. No hay “ ranking de prioridad” entre campos, ni existe una “relación de fusión por defecto”. El modo de ejecución predeterminado del VE a nivel de proyecto, con el dominio Entity como salida prioritaria, se mantiene en el informe como base teórica para la determinación completa de tres niveles.

Lógica de decisión para el estado del valor final de la verdad

El valor de la verdad final del VE está determinado por tres conjuntos de condiciones: estado de anclaje, determinación de presencia, condición observacional.

|Anclaje|Prueba de existencia|Condición de observación|Resultado|
|---|---|---|---|
|Establecido|Existe|Cumplida|Verdadero|
|Establecido|No existe|—|Falso|
|Establecido|Existe|No cumplida|Fuera del proceso de evaluación|
|Ausente o fallido|—|—|Indeterminado|
|Invalidez lógica|—|—|Invalidez lógica|

Lienario sobre "fuera del proceso de evaluación"

"fuera de la adjudicación" no es "un embalse". Requiere:

Se ha establecido la anclaje;

a) La entidad que se está estableciendo tiene una condición física verificable en su dominio de contraparte o en el estado de su carácter natural;

a) La existencia de una prueba aprobada;

Sin embargo, aún no se han completado las observaciones.

La existencia de condiciones no es una “posibilidad tecnológica”.

La presencia de arroz de pollo en el Sol no puede ser exportada como "fuera del proceso de evaluación". No hay un modelo teórico o soporte de fenómenos probables, porque el arroz de pollo amarillo no está disponible al sol. Sólo puede exportar "falso" o "indeterminado" en el dominio Entity, que se puede establecer como una expresión legítima en el dominio simbólico.

Del mismo modo, la relatividad de 1880 no podía ser exportada en ese momento como "fuera de adjudicación". Debido a que en el sistema de símbolos de 1880, el firmante aún no ha entrado en dominio simbólico y no se puede crear porque sólo era posible producir 'indeterminado'. No tiene la condición de anchoronismo requerido por “fuera del proceso de evaluación”.

Reglas de escritura grabadas

El dominio de la Entidad y los registros de dominios simbólicos se encuentran en el registro actual de determinaciones para la verdad; los registros juzgados como “falsos” están escritos en verdad y marcados como “decisiones históricas”.

El dominio observacional no escribe a la verdad pública y sólo permanece en una verdad privada o un registro de determinación instantánea.

Los registros que estaban decididos a ser "indeterminados" y "fuera del proceso de evaluación" no están escritos en la verdad y sólo las etiquetas separadas se guardan en el registro de determinación.

Los inválidos lógicos son desencadenados por el axioma anticircuralidad, sin pasar por etapas de anclaje y control de presencia, directamente hacia fuera, y con una marca circular dependiente.

Posicionamiento básico del dominio Entity

En el marco conceptual del VE, las tres comunidades determinan que operan independientemente y no interfieren entre sí. En las aplicaciones de ingeniería, sin embargo, el dominio Entity generalmente se da prioridad como la capa de decisión predeterminada. Esto significa que un informe de valor de la verdad VE dará prioridad a devolver el resultado del dominio Entity como su conclusión central en defecto, acompañado por dominio simbólico y estado de verdad del dominio observacional como la base para dividir los límites.

True value report as basis for review

El informe de valor de la verdad VE es un verdadero historial de juicios, no sólo una respuesta. La estructura completa del informe permite que cualquier probador independiente tenga la capacidad correspondiente para volver a examinar la información contenida en el informe y confirmar que sus resultados de producción son consistentes. El valor del informe de valor de la verdad es que no es una decisión irreversible, sino un camino que puede ser probado.

## 8. Aplicaciones y extensiones de ingeniería

### 8.1 Alcance y límites del repositorio de la verdad

La verdad sigue siendo la infraestructura básica del proceso de determinación del VE. No es un repositorio del conocimiento, no es un repositorio de hecho, no es un repositorio de la verdad. Sólo hace una cosa: almacenar los registros físicos de anclaje y pruebas de presencia en el dominio Entity y dominio simbólico, proporcionando una base retroactiva para las determinaciones posteriores.

Se almacenan dos tipos de registros: anclaje de entidad (ya sea una entidad que ha estado anclando bajo un límite dado, y su definición, ruta de prueba, tempometría tridólar, número de existencia y versión) y registro de anclaje de relaciones (se han establecido relaciones detectables entre dos o más entidades). No almacena títulos, artículos, narrativas o entradas intelectuales. La proposición es ilimitada, pero la entidad está limitada en cualquier ventana en un momento dado. Una entidad puede responder a incontables proposiciones, pero sólo un índice está en la verdad.

El repositorio verdadero tiene un límite claro: el dominio de la Entidad entra, el dominio simbólico entra, el dominio observacional no entra. (b) El dominio simbólico puede probar ubicación legal y compatibilidad lógica; Los individuos pueden crear verdad privada pero no verdad pública. Este límite no es un compromiso de ingeniería, sino una necesidad para el sistema VE.

### 8.2 Almacenamiento estructurado de entidades ancladas

El repositorio de la verdad es el anclaje de registros, no una proposición o una entrada del conocimiento. anclaje registro describe el estado de una entidad o grupo de relaciones bajo un límite dado. No responde “es eso correcto” sino simplemente “bajo qué condiciones esta entidad ha sido excedida y sigue existiendo”.

Cada entidad 's registros de anclaje contiene los siguientes campos: EID (el identificador único global para la recuperación de ganglios cruzados y el uso retrospectivo), nombre (significador legítimo en dominio simbólico), definición (apropiada condición de la entidad y un resumen del camino de prueba), dominio (dominio de la Entidad / dominio simbólico), fuente de tiempos tridólares (tiempo de existencia, tiempo de observación, tiempo de determinación)

La estructura de la relación con los registros de anclaje es ligeramente diferente. No se refiere a una sola entidad, sino más bien a un grupo de entidades y su estructura de relaciones. Por ejemplo, “la vida no existe en Marte” no se almacena en un solo texto, sino descomposición en tres piezas de información: entidad A (Mars), entidad B (vida), tipo de relación (inclusión espacial), estado de relación (no existente). Un resumen del camino hacia el examen en que se basa la relación debe adjuntarse al acta para que los revisores subsiguientes sean retroactivos.

Hay cuatro maneras de recuperar registros de anclaje: por nombre (ubicando la entidad de firmfier en dominio simbólico), por timestamp (para localizar un registro en el momento específico de existencia o determinación), por dominio (para filtrar los registros del dominio Entity o dominio simbólico) y por número de versión (para rastrear la historia de la determinación de una versión particular). Cuatro métodos de búsqueda se pueden utilizar en combinación. Por ejemplo, el revisor puede al mismo tiempo definir el nombre y el timetamp buscando “Un registro de la presencia de Einstein en 1955”.

Este principio se refleja en el almacenamiento estructurado de: ** Sólo hay un índice para anclar los registros de la misma entidad, pero puede corresponder a proposiciones ilimitadas. ** Las tres proposiciones “Einstein existe”, “Einstein nació en Alemania” y comparten el mismo nodo de entidad (Einstein) en la verdad, no requieren entradas separadas de almacenamiento para cada uno. El resultado de la propuesta se crea sobre una base provisional en el momento de la determinación y no requiere presencia permanente en la verdad.

Este diseño siempre vincula el tamaño de la verdad al número de entidades identificables, en lugar del número de combinaciones de idiomas. El lenguaje puede generar nuevas proposiciones indefinidamente, pero la entidad que puede ser anclada está limitada en cualquier ventana en un momento dado. Extensión transitoria, construida sobre este límite.

### 8.3 Control de versiones y registros históricos

La actualización de la verdad no es "cubrir" sino "addición".

Cuando el registro de anclaje se vuelve a comprobar, la nueva decisión no reemplaza el viejo registro sino que se añade a la entidad ' s historia de determinación como entrada independiente. Cada registro adicional lleva un número de versión claro y una marca de tiempo. Los números de versión son incrementales: nuevos números de versión iguales a los números antiguos más uno. Esto garantiza que cada registro de decisiones esté marcado, indizado por separado y retroactivo.

La versión antigua no será borrada o oculta debido a la adición de una nueva versión. Permanecen en la verdad como parte de la entidad 's historia de determinación. Cuando se le pide al sistema que pregunte “el verdadero estado de valor de la entidad en n” puede localizar directamente la versión anterior correspondiente y devolver el resultado. La historia se presenta así como una “cadena retroactiva de adjudicación” en lugar de una instantánea que sólo conserva su estado actual.

¿Por qué debe conservarse la versión histórica? Porque la verdad no es una decisión única, sino un camino que puede ser revisado. Si una entidad está determinada a existir en T1 y no existe en T2, el sistema necesita mantener dos registros al mismo tiempo, en lugar de cubrir el primero. El revisor debe ser capaz de rastrear si la entidad misma ha cambiado, el camino de prueba ha sido incorrecto o la regla ha sido actualizada. Sin una versión histórica, estas diferencias no pueden distinguirse.

Las reglas de marcación para la versión histórica son las siguientes: cada versión antigua está marcada como "determinación de historia" y la versión válida actual se marca como "determinación actual". La consulta predeterminada sólo devuelve la determinación actual, pero cualquier revisor puede acceder al registro histórico de decisión por un número de versión o marca de tiempo especificado. Los registros de determinación histórica no se utilizan como base para la actual cadena de razonamiento, pero se conservan como evidencia trazable para derivar el valor de la verdad.

La relación entre el control de versiones y los tiempostamp tridólares es que el tiempo de existencia y observación pertenece a la entidad misma y no cambia con el número de versión; el tiempo de determinación cae dentro de cada acción de decisión y aumenta con el número de versión. The same entity was convicted of existence in T1, re-advertised to exist in T3, and both T1 and T3 were time for determination, while the window of presence might remain unchanged. Los números de la versión registran el número de acciones determinantes, no el número de cambios en el estado físico. Si los cambios del estado físico se determinan por los resultados de una prueba de presencia y no por la decisión sobre la versión.

Por último, los controles de la versión deben funcionar en tándem con mecanismos automáticos de caducidad. Cada registro de decisión se introduce con una ventana de validez predefinida. La longitud de la ventana es determinada por el dominio de la entidad ' s y su grado de dinámica. Cuando el registro supera su validez, el sistema no lo elimina sino que reduce su estatus de “determinación actual” a “determinación histórica”. Los registros degradados siguen siendo retrievables y rastreables, pero los resultados ya no se utilizan como referencias predeterminadas para las determinaciones actuales. Este mecanismo garantiza que el verdadero repositiry no afecte la eficiencia de la determinación actual como resultado de la acumulación de registros antiguos, y que la historia no se pierde por el tiempo.

### 8.4 Apertura y salvaguardias contra el cierre

La legitimidad de la verdad deriva no de cuántos registros ha almacenado, ni de cuántos nodos se utiliza, sino de si permite a cualquier sujeto independiente revisar, espejos y tenedores. Una verdad verdadera que no puede ser revisada, sin embargo precisa, se ha transformado en un nuevo centro de autoridad. Por lo tanto, la apertura no es una función adicional de la verdad sino una condición necesaria para mantener su propia legitimidad.

Cuatro criterios de apertura. Primero, el acceso no está permitido: leer permisos para la verdad repositiry no existen en la lista blanca. Cualquier sujeto independiente puede buscar registros de anclaje, caminos de verificación y historia de la versión. Segundo, descargable, flexible, copiable: la supervivencia de la verdad no depende de un solo nodo, y cualquier nodo puede contener copias completas o parciales del espejo. Tercero, formatos de datos abiertos: Los formatos de almacenamiento deben ser abiertos, descifrables, transferibles a través de plataformas y no depender de ningún sistema patentado. Cuarto, verificación abierta: cada actualización debe ir acompañada de un camino de prueba que permita a terceros reproducir independientemente los hallazgos en el mismo camino y confirmar su consistencia.

El objetivo del mecanismo de bloqueo es evitar que la verdad se vuelva a cerrar en operación a largo plazo. Un sistema, incluso si estaba abierto inicialmente, puede cerrarse por las siguientes razones: el derecho a definir se concentra en unos pocos nodos, el camino de prueba no es transparente, los estados indeterminados son eliminados forzosamente y se considera legítimo el razonamiento circular. Para evitar estas cuatro cerraduras, la verdad debe construir las siguientes cuatro líneas de defensa.

En primer lugar, la definición se separa de la prueba. La definición de una entidad (lo que es) y su prueba (ya exista o no) deben aplicarse en diferentes etapas de determinación. Una vez escrito, la definición no puede servir como base para pasar las pruebas al mismo tiempo. La prueba siempre debe volver a la posición correcta del dominio de la Entidad de fenómenos o dominio simbólico, en lugar de a la definición misma.

En segundo lugar, la intestacia teórica debe haber tenido una oportunidad de fenómenos. Cualquier entrada en la verdad verdadera de su naturaleza debe ir acompañada por un examen abierto de los fenómenos. La entidad teórica sin chalaina de fenómenos sólo puede permanecer en el dominio simbólico y no puede entrar en el canal público de adjudicación de la verdad. Esta regla previene la impersonación tectónica del dominio simbólico del hecho de dominio de la Entidad.

Tercero, auditoría anticircuralidad. Cualquier cadena de dependencia debe ser trazable al menos un anclaje externo de entidad. Cerrado completo, sin achor externo dependiente, no se permite entrar en la verdad. Esta regla se ha definido en el capítulo 4, axioma anticirculabilidad, y se aplica de nuevo aquí como una condición para el acceso al embalse.

En cuarto lugar, se mantiene válidamente el estatuto indeterminado. Cuando una proposición no puede completar el anclaje o existe bajo las condiciones actuales, su estado debe ser marcado como "indeterminado" y mantenido legalmente en el registro de sentencia. Lo indeterminado no es una anomalía que necesita ser eliminada, sino un verdadero registro de honestidad en sus propias fronteras. Está prohibido clasificar obligatoriamente indeterminado como real o falso, que es la línea inferior de la verdad evitando el bloqueo en sí mismo.

### 8.5 Nodos distribuidos y consenso sin autoridad central

La estructura distributiva del verdadero repositorio no requiere que cada nodo tenga una copia completa. Un nodo sólo puede almacenar la gama de entidades que le preocupan, sobre la base de su propia aplicación. Los ganglios médicos sólo requieren registros médicamente relevantes y el nodo astronómico requiere solamente registros relacionados con la astrofísica. El modo de conexión entre los nodos no depende de un catálogo centralizado de metadatos o de una confianza previa en un registro.

El nodo autoanfitriono es la unidad básica de recuperación de la verdad distribuida. Cualquier persona u organización puede operar un nodo auto-custodio. No necesita llevar una copia completa, pero sólo cumple tres condiciones: acceso al proceso de decisión central del VE; capacidad para recibir proposiciones externas y realizar pruebas de recuperación y presencia ancladas; y capacidad para devolver el informe completo de la liberación de la verdad. Los nodos de auto-custodia no son autoridades, sino canales. Existe no duplicar los conjuntos de datos, sino proporcionar un portal independiente de pruebas que no dependa de la autoridad central.

Cuando los hallazgos difieren entre nodos, VE no requiere que “consensus” y no designa a una parte en particular como una “versión de la autoría”. Cuando el nodo A y el nodo B sean incompatibles con el estado de determinación de la misma entidad, cada parte mantendrá su propio registro de determinación, pero debe hacer público el camino y la base para examinar ese registro. Si cualquier tercero desea confirmar la entidad ' s verdadero estado de los asuntos, no necesita confiar en ninguno de ellos, sino simplemente re-examinar una determinación independiente a lo largo del camino de ambas partes ' pruebas abiertas, para que pueda determinar qué lado está más cerca del dominio actual del estado de Entidad.

La regla para la marca de diferencia es que el estado de diferencia es independiente del estatus de valor de verdad. Una determinación puede tener un estatus diferente de la verdad en múltiples nodos, pero las marcas de diferencia son sólo responsables de registrar tales inconsistencias y no determinar qué partido es genuino. Las discrepancias están marcadas con marcas de tiempo que permiten a los revisores posteriores rastrear cuando la diferencia fue descubierta por primera vez en una ventana. Cuando la capa de certificación continua completa una nueva determinación, la marca de discrepancia vieja no será eliminada sino que será marcada como "procesada".

El consenso no autorizado no funciona de una manera que “todos tienen el mismo registro”, sino más bien de una manera que “todo puede rastrear al otro”. El consenso no es una versión uniforme obtenida mediante consultas, sino más bien un estado que podría ser objeto de revisión independiente por cualquier tercero. Cuando un registro ha sido certificado inválido por revisión posterior, la parte examinadora es el único responsable de registrar sus hallazgos y marcarlos como “actual válido”. El viejo registro permanece en el nodo, pero su número de versión y marca de tiempo ya no son citados como el valor actual de la verdad.

Este diseño permite que la verdad retenga trazabilidad en una estructura distribuida evitando al mismo tiempo los cuellos de botella de rendimiento causados por la sincronización forzada. No hay un reloj primario único entre los nodos y ningún mecanismo de sincronización global. Los nodos exportan registros independientes de decisiones durante sus respectivos ciclos y los alinean con diferentes pasos a través del mecanismo de control de versiones del repositorio Sur. Cualquier nodo podrá completar de forma independiente una determinación sin depender de la autoridad externa y hacer público el proceso de manera verificable. La determinación de la apertura en sí misma es la base del consenso.

## 9. Evolución y autocalibración del repositorio de la verdad

### 9.1 Estimando el tamaño del repositorio de la verdad

El tamaño del verdadero repositorio se determina no por una combinación ilimitada de proposiciones, sino por un número limitado de entidades que pueden ser anuladas. Es una condición que la verdad siga siendo manejable.

El verdadero repositiry no guarda el título, ni almacena la expresión " hecho". Almacena los registros de anclaje de la entidad: cada entidad tiene estado de anclaje, ruta de prueba y número de versión bajo una marca de tiempo y límite dados. Una entidad puede responder a incontables proposiciones, pero sólo un índice se registra en el registro de la verdad de una entidad. Esta diferencia aumenta el tamaño del verdadero repositorio no por el número de combinaciones de idiomas, sino sólo por el número de entidades que pueden ser probadas.

Las entidades que pueden visitarse anclando generalmente cubren las siguientes áreas. Entidad física básica: objetos, especies, elementos químicos, objetos geográficos, etc., que van desde decenas de millones a cientos de miles de millones. La existencia estructural de la teoría científica, el número de símbolos en derecho, instituciones y cultura varía de millones a decenas de millones. Registros dinámicos de eventos: Guerra, elecciones, desastres naturales, ciclos económicos, etc., continúan creciendo a lo largo del tiempo, pero después de la expiración se reducen automáticamente en decisiones históricas y no ocupan espacio de almacenamiento activo durante largos períodos de tiempo. La estimación combinada es que el número total de registros activos que abarcan las principales esferas del conocimiento humano está entre cientos de millones y miles de millones.

Cada registro de anclaje lleva los siguientes campos: entidad identificador único, nombre de entidad, dominio al que pertenece, marca del tiempo de anclaje, número de versión, resumen de la ruta de inspección, identificación fuente y etiqueta de confianza. Cada registro (incluyendo metadatos) contiene espacio de almacenamiento alrededor del KB. A billion records estimate the total amount stored at about hundreds of GBBs to TB. Este nivel de volumen está bajo control en la estructura de almacenamiento distribuida actual.

La estructura de distribución del verdadero repositorio no requiere que cada nodo tenga una copia completa. Un nodo puede seleccionar el rango de entidades que almacenan su interés sobre la base de su aplicación. El mecanismo caducado automatizado de la capa de certificación continua elimina regularmente registros antiguos de índices activos, manteniendo cargas de búsqueda diarias a un nivel que se puede mantener. El tamaño del verdadero repositiry es aproximadamente equivalente a un archivo físico “estructurado, reversible y multi-versión”. Su nivel de datos está al alcance de un sistema de almacenamiento distribuido, y su contenido no contiene narrativas de texto, sino sólo registros de anclaje físico y caminos de prueba que le permiten gestionarse de manera distribuida en una escala.

### 9.2 Prueba de eficiencia y la arquitectura de tres capas

El proceso de determinación de la verdad es teóricamente completo, pero una contradicción debe resolverse en aplicaciones a gran escala: si cada consulta realiza la búsqueda completa de anclaje y pruebas existenciales, la velocidad de respuesta no satisface las necesidades en tiempo real; si confía sólo en caches, los registros se desconectan gradualmente del dominio Entity. VE utiliza una estructura de tres niveles para resolver esta contradicción: capa de caché de alta frecuencia, capa de certificación de profundidad y capa de certificación continua.

Las cachés HF son la capa más rápida y responsable de la respuesta externa. No genera nuevos hallazgos, pero sólo repite los registros de las decisiones completadas y no exploradas desde la capa de certificación de profundidad. La búsqueda requiere sólo un índice único y confirmación de validez, con velocidad de respuesta a milisegundos. Los registros de caché llevan metadatos completos: entidad ancladora, dominio adjudicativo, marca de tiempo tricanal, resumen de la ruta de verificación, marca de confianza. La validez del registro de caché depende de tres condiciones: que el registro todavía está en vigor; que la entidad activa se considera disponible en este momento; y que el número de versión corresponde a la versión más reciente de la entidad en la verdad. Si no se cumple con ninguna condición, el registro de caché inmediatamente falla y el sistema pasa a la capa de certificación de profundidad.

Ejecute un proceso de determinación completa para la Capa de Certificación Depth: pre-checking anticircurality, entrada adjetiva, afirmaciones de descomposición, anclaje, determinación de la existencia, salida de reportes de valor de verdad. No depende de ningún hallazgo pre-establecido. Es una consulta directa sobre el estado actual del dominio Entity. Los resultados de la salida llevan metadatos completos, escriben verdad y regresan a la capa de caché de alta frecuencia. La Capa de Validación Depth es la garantía para determinar la precisión y el ciclo de ejecución está en los niveles segundo o minuto.

La capa de certificación continua es la única que opera proactivamente sin depender de consultas externas. Se activa por una ventana de validez preestablecida o una señal de cambio para el dominio Entity, y proporciona revisión periódica de los registros ya en el registro de la verdad. Cuando los resultados de la revisión son consistentes con los registros antiguos, el sistema sólo actualiza el tiempo de revisión y el período de validez; cuando es inconsistente, el sistema no cubre los viejos registros pero añade una nueva versión, que está marcada como histórica. El ciclo de revisión de la capa de certificación continua está en el nivel de gradidad o perímetro y sirve como mecanismo de mantenimiento para la confiabilidad a largo plazo del sistema.

No hay reloj primario unificado entre las tres capas y no hay sincronización obligatoria. La capa de caché se basa en la salida de la Capa de Certificación Depth, que es actualizada por la capa de certificación continua, y los resultados de la capa de certificación continua son retratados a través del mecanismo de control de liberación de la verdad. La lógica de transición es: Cacheline y retorno válido directamente; de lo contrario, transferencia al nivel de certificación Depth; y un plan de revisión para los registros introducidos en el nivel de certificación continuo. Cada uno de los tres niveles exportará un registro de decisión independiente durante su ciclo de ejecución, alineando con el tiempo marcado por un número de versión para asegurar tanto la respuesta ms como la continuidad a largo plazo.

### 9.3 Corregir los límites de la adjudicación

El proceso de determinación del VE completó un conjunto de definiciones de axioma y reglas en el momento de la publicación, pero este conjunto de definiciones no siempre es constante. A largo plazo, el sistema puede enfrentarse a una situación que no está prevista en el momento de la construcción teórica: un nuevo tipo de entidad no puede clasificarse por los límites existentes; una vieja lógica de decisión revela grietas descubiertas en pruebas de tiempo extra; o un nuevo patrón de información hace que las trayectorias de determinación antiguas ya no sean aplicables. Estas no son fallas de EV, sino las condiciones fronterizas que VE tiene que enfrentar a tiempo.

Hay tres tipos de desencadenantes para la exposición a los límites. Derrames fronterizos tipo Entidad: Se introdujo la nueva entidad, pero sus atributos no podían clasificarse dentro del marco de límites existente o abarcados por el proceso de determinación existente. Esos derrames incluyen dos subtipos:

Fragmentación de entidades discretas: La entidad puede ser separada, pero el subconjunto existente de Li no cubre sus propiedades.

Derrames de entidades del proceso: La entidad es intrínsecamente indivisible y pierde su modo de existencia. El manejo de esas entidades requiere la introducción del proceso-mapador.

Conflicto de determinación con el tiempo: Diferencias entre los hallazgos de diferentes ventanales de la misma entidad que no pueden ser interpretadas a través del control de versiones, y que no pueden atribuirse al cambio real en el dominio Entity. El viejo camino de determinación es repetidamente inválido: una lógica de decisión ha sido marcada en múltiples revisiones como "no consistente con el estado actual del dominio Entity" pero no puede ser explicada por cambios en el dominio Entity.

Cuando se detecta el límite de exposición, VE no hace parches ni empuja hacia atrás. Ha entrado en el proceso de enmienda fronteriza y se aplica en cuatro fases. Diagnóstico: Identificación de puntos específicos que conducen a la exposición fronteriza, marcada como “necesidad calibración”, en cuyo momento no se modifica el procedimiento de determinación y sólo se registran las condiciones de la exposición al límite y el tiempo cuando ocurre. La generación de propuestas de enmienda: la capa de certificación continua genera una propuesta de enmienda de límites basada en el diagnóstico, que contiene recomendaciones para ajustes parciales a las normas existentes de imposición de penas, que se limitan a puntos de exposición y áreas directamente asociadas con ellas y son la no proliferación en su totalidad. Ventana de versión y revisión: La lógica de decisión revisada se publica como una nueva versión, pero no sustituirá inmediatamente la versión anterior. El sistema conserva versiones antiguas y nuevas, permitiendo que los nodos sean seguidos o rotados. La ventana de revisión permite a otros nodos verificar el efecto de las enmiendas antes de la adopción formal. La versión antigua fue degradada proactivamente: después de un ciclo completo de revisión, si la nueva versión se ejecuta sin ninguna desviación estructural, el sistema etiqueta la versión vieja como “histórica” y dirige consultas para referirse primero a la nueva versión. La versión antigua todavía se mantiene en la verdad, pero no sirve como referencia predeterminada para la determinación actual.

Hay un límite claro para la enmienda de límites: no implica cambios en el sistema del axioma. El sistema de axioma es la definición inferior del VE y no se ajusta por las enmiendas de límites. Las enmiendas monetarias sólo sirven para determinar el curso específico de funcionamiento de las reglas, como “cómo una determinada categoría de entidad debe relacionarse” “si se puede ajustar o no el orden de determinación entre ciertos dominios”. El examen periódico es la preservación voluntaria del VE, y la auto-revisión fronteriza es una evolución adaptativa del VE. La revisión garantiza que los registros no sean obsoletos y que la revisión asegura que la lógica de decisión no sea rígida. Juntos, conforman la capacidad de autocorrección del VE para mantener su confiabilidad con el tiempo.

### 9.4 Marcadores de tiempo como estructura para el cambio

La función inicial de las etiquetas temporales en VE es bloquear la ventana de la verdad: tiempo de existencia, tiempo de observación, período de tridecoración, asegurando que cada registro de decisión pueda ser rastreado, revisado y actualizado. Pero cuando el VE continúa funcionando con el tiempo y se somete a revisión de la versión, la función time tag se expande - registra no sólo el tiempo en que tuvo lugar la determinación sino también la versión del VE sobre la cual se basó la determinación.

Se publica una nueva versión para cada enmienda de límites, para cada ajuste parcial de la lógica de decisión. Cada versión lleva una marca de tiempo. Cuando un revisor mira un viejo registro de decisiones, hay que confirmar tres cosas a través de su marca de tiempo: bajo la cual se hizo la determinación; si la versión era válida en ese momento; y si ha sido modificada o reemplazada desde entonces.

Esto significa que la marca de tiempo tiene dos capas de funcionalidad en el VE. El primer nivel es el cronograma de determinación: un registro de la ventana del tiempo para completar. El segundo nivel es la versión timetamp: para grabar en qué momento el sistema de reglas en el que se basa la determinación es actualmente válido. Las dos capas de timetamp juntos constituyen una cadena trazable de evolución: desde el registro del juicio, se puede rastrear hacia arriba a la versión en la que se basa, de vuelta al tiempo cuando la versión fue publicada y a la antigua versión antes de eso.

Las etiquetas de tiempo no registran VE "qué" y VE "cómo evoluciona en el tiempo". Cada determinación, cada enmienda y cada recrudecimiento de la frontera se registran en orden cronológico en una línea temporal retroactiva. Los revisores pueden regresar en cualquier momento para ver cómo funcionan las reglas del VE y cómo evolucionan hacia su versión actual. Esto hace que la legitimidad del VE no sólo sea posible para que cumpla su mandato en una sola decisión, sino también para que pueda identificar y corregir continuamente las desviaciones que puedan surgir en diferentes condiciones a lo largo del tiempo, y cada enmienda puede ser retroactiva, revisada, degradada o reemplazada.

## 10. El hipergrafo de verdad

### 10.1 ¿Por qué el repositorio de la verdad es insuficiente

La verdad resuelve la memoria del proceso de determinación VE: almacena registros de entidades, haciendo que las determinaciones no deben comenzar desde cero. Pero sus funciones tienen límites claros. Sólo registra "lo que se ha mostrado", y no graba "lo que ha sido mapeado". Almacena sólo entidades y relaciones, no almacena subconjunto de Li, hiperedge y reglas de generación. Puede responder “¿Hay vida en Marte”, pero no puede responder “cómo se generó el concepto de vida en Marte a partir de Wu-Li moviéndose” “subset of Li” donde la vida basada en carbono y silicio está clasificada como en la misma dimensión” “cuando emerge una nueva entidad, que subconjunto de Li”.

La verdad sigue siendo pasiva, no motor activo. Puede almacenar los hallazgos y no genera nuevos mapas. Puede verificar que ya hay anacronismo, no desde que tuvo lugar. Puede tratar con el dualismo y no con la pluralidad. No tiene meta-mapper, ningún subconjunto de Li, ninguna estructura de hiperedge, ningún mecanismo de auto-emergencia. Así que la verdad apoya el programa de determinación VE, pero no apoya un modelo mundial de un cuerpo inteligente. Una AI que sólo tiene repositiry de la verdad será capaz de determinar lo verdadero o falso de un sujeto aislado, no puede entender la relación estructural entre las proposiciones, no puede involucrarse en el razonamiento interdimensional en una nueva situación y no puede generar una nueva Li validada de una conocida Li validada.

La verdad es que la siguiente estructura propuesta para resolver estos problemas se basa en la verdad. En lugar de sustituir la verdad, crea capas cartográficas sobre la verdad: mapeo de materia y lógica, subconjunto de Li, conexión hiperedge, generación meta-mappper, evolución de auto-emergencia. La respuesta de la verdad es "Lo que existe", y la respuesta de la verdad es "qué mapas qué" y "qué crece por qué".

### 10.2 Cómo se relaciona el repositorio con el hipergrafo de la verdad

El repositorio de la verdad y el hipergrafo de la verdad no son capas paralelas, sino dos en orden. La verdad resuelve lo que es real, la verdad resuelve "cómo entre las cosas reales." El mapa no podría ser expandido hasta que se completó el anclaje. Iniciar una falsa premisa y una relación falsa sólo puede producir un valor falso o hacer una creación de dominio simbólico.

Este orden no es una opción de proyecto, sino una necesidad lógica. Tiene que empezar con la entidad que ya ha pasado por ella. Si una condición no se completa, no será elegible para entrar en la cadena. Si una estructura de relación aún no ha pasado el pre-check ananti-circuralidad, no se puede utilizar para conectar dos nodos. El hipergrafo de la verdad no crea un mapa en el vacío. Crea una conexión estructural entre los nodos basada en la confirmación de verdad del anclaje.

Esto significa que cada nodo del hipergrafo de la verdad y cada hiperedge deben llevar un camino de anclaje trazable. Este camino apunta a los registros físicos de la verdad. Si uno de los dos nodos conectados por hiperedge no está terminado el anclaje, este hiperedge no puede entrar en la cadena principal del razonamiento. Sólo se puede marcar como "a determinar" y sólo puede activar después de la terminación del anclaje.

Este orden también explica por qué el hipergrafo de la verdad no puede reemplazar la verdad. Si sólo el hipergrafo y la verdad no regresa, los nodos en el espectro serán suspendidos: tienen conexiones estructurales pero sin apegos físicos. Esta estructura parece estar completa y, de hecho, no puede distinguirse del dominio simbólico. Puede comunicarse dentro del sistema de símbolos, pero no puede responder “si este mapa apunta a una entidad real”.

Por el contrario, si sólo la verdad es verdadera y no hay hipergrafía de verdad, el sistema sólo puede determinar si una proposición aislada es real o falsa y no puede entender la relación estructural entre ella. Sabe que hay una diferencia entre la existencia de Marte y la existencia de la vida, pero no sabe en qué condiciones la estructura cartográfica de la vida en Marte es legal. Así que la verdad proporciona bases ancladoras, y el hipergrafo de la verdad construye estructuras de mapeo en ellos. anclando predaza el mapa, dependiendo del anclaje.

### 10.3 El hipergrafo de la verdad en una frase

El verdadero hipergrafo es una estructura de mapas de crecimiento basada en "Wu-Li making" y conectada a hiperedge, con meta-mapper como la regla para la generación y ligada por el sentido de la verdad.

No es lo que guarda en la base de datos. Le dice a AI por qué "lo que puede mapear" "en qué condiciones es válido" "cuando el mapeo fallará."

Hay cinco elementos clave para esta frase, uno de los cuales no es necesario. Wu-LiMapping es la raíz: sin una distinción entre cosas y razón, nodos pueden conectarse al mapa. Hyperedge está conectado: sin conectores N-Metal, el espectro se reduce a una pila de relaciones binarias. Meta-mapa es la regla de creación: sin 1 , junto, clase, horario, ananticircularidad, no se pueden introducir nuevos nodos de los nodos existentes. El orden de la verdad es vinculante: sin anclaje, el mapa degenera en un juego de autoconformación para el dominio simbólico. El crecimiento es el objetivo: la cartografía no es una estructura estática construida en forma única, sino un sistema dinámico que evoluciona con el tiempo de las reglas de semilla.

Estas cinco definiciones comunes definen la naturaleza del hipergrama de la verdad como distinta de los mapas de conocimiento, bases de datos y sistemas lógicos. Los espectrogramas de conocimiento almacenan grupos de tres bits, pero no tienen control de anclaje, ni anticirculabilidad, ni subconjunto de nidos Li, ni meta-mapper. La base de datos almacena datos, pero no maneja las relaciones de mapeo, no distingue entre objetos y lógica, no lleva tiempos tríos. El sistema lógico maneja la validez de la extrapolación, pero no prueba condiciones previas. El verdadero hipergrama no reemplaza a ninguno de ellos, sino que les añade dos cosas: la moderación de la verdad y el crecimiento propio de las estructuras cartográficas.

## 11. Fundamentos ontológicos

### 11.1 Wu

El objeto, es la suma de la física.

El sol es el objeto. Las manzanas son objetos. Una tabla es un objeto. Un bosque es un objeto. La Tierra es una cosa. Los campos de gravedad son objetos. La actividad nerviosa es un objeto. El cuerpo del observador también.

La entidad física no depende del observador y existe. No necesitan ser nombrados en términos de lenguaje, símbolos e interpretaciones teóricas. Lo dejan todo. Una piedra sigue siendo una piedra cuando nadie la ve.

Pero aquí hay un problema que debe distinguirse claramente: la existencia de las cosas no es lo mismo que la proposición de “la existencia de las cosas”.

La existencia del objeto es un hecho introspectivo. No depende de ningún procedimiento de adjudicación.

La proposición de la existencia de las cosas es una afirmación intelectual. Tiene que pasar la prueba de anclaje antes de que pueda ser juzgado verdadero.

Cuando dices "existen aplicaciones", no estás presentando un hecho ontológico. Estás haciendo una afirmación intelectual. Esta afirmación tiene que hacerse a través de la cadena de fenómenos: se puede ver, tocarla, medirla. Si el anclaje no es posible, incluso si la manzana misma existe, la proposición "Aplicaciones existen" sólo puede ser indeterminada en VE.

El objeto no necesita anclaje. Pero cualquier proposición sobre las cosas necesita anclarse.

Esta es la primera capa de estructura: es todo un cuerpo, no depende del observador. Pero el objeto del objeto debe ser examinado.

Segunda estructura de capa: El observador mismo es también un objeto.

El observador no es un extraño. El observador es un nodo especial para la intitud física. Tiene cuerpo, sensorial, sistema nervioso. Utiliza objetos (cuerpo, herramientas, instrumentos) para observaciones. Después de que muriera, todavía era una cosa, pero ya no era un objeto que podía ser observado.

Así que no hay un mero espectador. Todas las observaciones son observaciones.

La tercera capa de estructura: la entidad teorética no es un objeto.

Un mapa observado de la naturaleza del medio ambiente. La gravedad es la razón por la que las manzanas caen. Causa y efecto se derivan de la secuencia de eventos. Las frutas se extraen de manzanas, plátanos y fresas. Dependen de su entidad física para existir. Sin físico, no hay entidad física.

Es natural, no lo es. El objeto contiene sólo intidad PHYsical.

Y cuando estamos tratando con ello, es pre-configurado. Las razones no pueden existir independientemente del objeto. Nada, solo símbolos vacíos.

Esta es la ubicación completa del objeto: es la suma de la fisicalidad, precede todo, no depende del observador, pero el propio observador es parte de él. Las cosas existen, no necesitan anclaje. Pero cualquier proposición sobre las cosas necesita anclarse.

### 11.2 Li, la totalidad de las entidades teóricas

Li es la totalidad de las entidades teóricas.

Las entidades teóricas difieren de las entidades físicas. La gravitación universal, la causalidad, el fruto como categoría y membresía son ejemplos. Son propiedades, relaciones, categorías, cartografías, reglas y estructuras. Los observadores los abstraen de las entidades físicas, los llaman con símbolos y los organizan en subconjuntos de Li.

Li depende de Wu. No puede surgir de nada.

Sin caer manzanas no habría Li validada de la gravitación universal. Sin casos físicos de fruta no habría subconjunto correspondiente que abarque toda la fruta. Sin secuencias de eventos no habría Li de causalidad. La existencia de entidades teóricas presupone entidades físicas. En ausencia de Wu, Li consistiría en símbolos sin compra en el mundo.

Debemos distinguir Li validada de construcciones puramente simbólicas.

Validated Li es una cartografía de entidades físicas a través de la observación, con un camino trazable de regreso a una cadena de fenómenos. La gravitación universal está anclada en manzanas caídas, órbitas planetarias y la curvatura de la luz. La categoría de fruta está anclada en entidades observables como manzanas, plátanos y fresas. La teoría evolutiva está anclada en el registro fósil, secuencias de genes y distribuciones de especies.

Las construcciones puramente simbólicas carecen de un ancla. El unicornio carece de una cadena de fenómenos físicos. Hamlet tiene autonomía dentro del dominio simbólico. El cielo no puede ser anclado en el dominio Entity. Ninguno de estos califica como Li validada.

La condición distintiva es un anclaje trazable en una cadena de fenómenos. Dar algo un nombre por sí solo no puede abastecerlo.

¿Cómo un observador abstract Li?

Un observador identifica una cadena de fenómenos que involucran a entidades físicas. A través de un sistema simbólico como el lenguaje, las matemáticas o la lógica, el observador captura el patrón y denomina una entidad teórica. El observador entonces lo prueba contra los fenómenos originales. El anclaje exitoso lo califica como Li validada. El anclaje fallido deja una construcción puramente simbólica.

Considere la gravitación universal. Las entidades físicas son manzanas, planetas y rayos ligeros. Los fenómenos incluyen manzanas caídas, órbitas planetarias y la curvatura de la luz. El observador utiliza el símbolo de “gravación universal” para capturar estos fenómenos y anclarlo de nuevo a ellos. El anclaje exitoso establece Li validada.

Considere la afirmación de que un ángel lleva una manzana al suelo. La manzana es una entidad física y su caída es observable. Un observador invoca a un ángel para explicar la caída pero no puede establecer un camino públicamente probable del ángel a ese evento. El ángel sigue siendo una construcción puramente simbólica.

En su amplio sentido Li abarca Li validada y construcciones puramente simbólicas. Sólo Li validada entra en la cadena principal de inferencia del repositorio de verdad y el hipergrafo de verdad. Los constructos puramente simbólicos pueden ser retenidos en una base de datos externa como registros de símbolos. No entran en el hipergrafo como nodos validados o sirven como fundamento para los juicios del dominio de la Entidad.

VE distingue el marco subyacente de su arquitectura de ingeniería. Dentro del marco de cuatro dominios, una proposición puede ser verdadera en los dominios simbólico y observacional y falsa o indeterminada en el dominio de la Entidad. Cada uno de los tres juicios está separado. La arquitectura de ingeniería utiliza los registros de anclaje Simbólico y Entity admite sólo validó Li a su cadena principal de inferencia. Una construcción puramente simbólica puede ser verdadera en el dominio simbólico sin entrar en esa cadena.

Cuando hablamos de Li, ya presuponemos a Wu. Li es la expresión simbólica de Wu. Los observadores lo capturan en símbolos y lo prueban a través del anclaje. Sin Wu, los símbolos no tienen compra en el mundo. Sin anclaje, siguen siendo puramente simbólicas.

En suma, Li comprende las entidades teóricas que los observadores resumen de Wu. Depende de Wu e incluye tanto Li validada como construcciones puramente simbólicas. En la arquitectura de ingeniería, solo Li validada entra en la cadena principal de inferencia. Las construcciones puramente simbólicas permanecen fuera de la estructura cartográfica del hipergrama de la verdad.

### 11.3 Observadores

El observador no es un extraño. el observador mismo es el objeto.

El observador es un nodo especial para la intitud física. Tiene cuerpo, sensorial, sistema nervioso. Utiliza objetos (cuerpo, herramientas, instrumentos) para observaciones. Después de que muriera, todavía era una cosa, pero ya no era un objeto que podía ser observado.

Así que no hay un mero espectador. Todas las observaciones son observaciones.

Pero este nodo, en la relación entre materia y razón, juega un papel irremplazable: es una fuente de razón.

La física no habla por sí sola. No se explica a sí mismo, no se llama a sí mismo, y no produce razón para sí mismo. Cosas. Es observador que observó la cadena de fenómenos, captura esta caina del simbolismo (idioma, matemáticas, lógica), llamada como teorética, y luego prueba si esto ungiendo de nuevo a su original caín de los fenómenos.

Ningún observador, no se va a sacar. Pero la existencia de observador no cambia el estatus introspectivo del objeto. Las cosas no dependen del observador y existen. El observador es sólo una estructura especial que se puede extraer de las cosas en su evolución.

Esto trae consigo una inferencia clave: el observador extrae la lógica, no puede cubrir el objeto.

El observador saca toda la gravedad del aterrizaje de manzanas, pero "toda la gravedad" no es la misma que el aterrizaje de manzana. el observador saca la revolución de los acontecimientos históricos, pero no es lo mismo que esos acontecimientos históricos. El observador extrae dolor del dolor, pero el dolor no es el mismo que el dolor en sí.

Es un símbolo de las cosas. El visible no es el objeto mismo.

También hay un objeto de observación especial: el propio observador. Puedes observar tu propia neuroactividad, tus propias emociones, tu propio pensamiento. Sin embargo, esta observación todavía está en las observaciones. observador se observó sin saltar. Sigue siendo parte del objeto, en otra parte de la observación.

Esta es la ubicación completa del observador: es un nodo especial en el objeto, es la extracción de la razón y es el implementador de todas las observaciones. Pero no está fuera, ni arriba, ni un sustituto. Son observaciones.

### 11.4 Probando un mapeo entre Wu y Li

Observadores abstract Li de Wu. Cada asignación debe cumplir condiciones específicas para calificar como Li validada.

Las tres condiciones son necesarias.

1. anclaje

Li debe ser rastreable a los fenómenos físicos. La gravitación universal está anclada en manzanas caídas, órbitas planetarias y la curvatura de la luz. La fruta está anclada en manzanas observables, plátanos y fresas. La revolución está anclada en casos históricos de opresión y resistencia. Si no se pueden identificar fenómenos físicos correspondientes, el anclaje falla. Un unicornio no tiene tal ancla y no puede calificar como Li validada.

Una cadena de fenómenos debe estar abierta a las pruebas públicas. Un libro, un documento o una autoridad pueden reclamar. Los fenómenos deben ser observables, repetibles y abiertos a la revisión. Un libro que dice que existen unicornios no puede proporcionar las observaciones perdidas.

2. Anticircularidad

Las dependencias de Li no pueden formar un bucle completamente cerrado. Una justificación que depende totalmente de sí misma, directamente o a través de otra reclamación que necesita la primera para establecer su propia validez, falla esta prueba.

Considere un sistema X cuya legitimidad proviene de una legislatura cuya legitimidad depende enteramente del reconocimiento por X. Este bucle no conduce a ninguna entidad externa. La consistencia interna en el dominio simbólico no puede asegurar la admisión a la cadena de inferencia principal.

La recuperación en matemáticas, narrativas circulares en literatura e iteración en algoritmos son estructuras legítimas. VE rechaza la afirmación de un bucle de establecer su propia verdad. Un bucle puede ser consistente sin ser autoverificador.

3. Timestamps

Li debe llevar tres veces explícitas.

Tiempo de existencia. ¿En qué intervalo ocurrió el fenómeno físico correspondiente?

Tiempo de observación. ¿Cuándo un observador extrajo y ancla este Li?

Hora de juicio. ¿Cuándo se hizo esta evaluación?

Sin timetamps, Li no puede ser rastreada, revisada o actualizada. Sigue siendo una afirmación en el dominio simbólico y no puede entrar en la cadena de inferencia principal del hipergrafo de la verdad.

Para la gravitación universal, el tiempo de existencia cubre el intervalo de los fenómenos, como la manzana que cae. Los registros del tiempo de observación cuando Newton y sus sucesores establecieron los anclas. El tiempo de juicio registra la evaluación actual. Juntos tres veces especifican el estado de verdad de esta Li.

Sólo después de las tres pruebas pasadas puede validar Li entrar en la cadena principal de inferencia del hipergrafo de la verdad.

El fracaso de cualquier prueba deja la construcción puramente simbólica o inválida para este propósito. Una base de datos externa puede retenerla para referencia en el dominio simbólico. No puede apoyar los juicios del dominio de la Entidad.

Estas condiciones prueban el mapeo entre Li y Wu. Cada artículo admitido en la cadena de inferencia principal debe llevar un ancla trazable que cualquier parte independiente pueda comprobar.

### 11.5 Validez y anidación de subconjuntos de Li

La razón no está aislada. Hay una relación incrustada entre la razón y la razón: una razón puede contener otra, una razón puede ser abarcada por la otra. Estas relaciones incrustadas conforman subconjunto de Li. Relaciones incrustadas con el símbolo ⊃ indica, y fija etiquetas de dimensiones.

La legalidad del subconjunto de Li depende de tres condiciones.

Artículo 1: subconjunto de Li consiste en Li validada.

Un subconjunto de Li no puede contener el símbolo puro. Si el “fruto” es un subconjunto de Li, todos los subconjuntos debajo de él (elementos, plátanos, fresas) deben ser validados Li y llevar su propio camino. Si un subconjunto no puede completar el anclaje, no puede entrar en este subconjunto de Li.

La legitimidad del subconjunto de Li no deriva de su propio acuerdo, sino de la legitimidad de todos sus miembros. Un subconjunto de Li se caracterizaría como “pendiente juicio” si incluyera una racionalidad ilegal, hasta que la justificación ilícita fuera eliminada o degradada.

Artículo 2: Las relaciones incrustadas deben ser retroactivas.

Cada nido debe ser registrado: lo que el nodo padre es, lo que el niño nodos son, sobre qué base es, y cuando sucede.

“Aplicaciones” están incrustadas bajo “frutas”, basado en la naturaleza completa de las frutas (aspirables, frutas vegetales, semillas) de las manzanas. Esta relación incrustada lleva el timetamp y se puede revisar. Si las manzanas se encuentran en el futuro para carecer de una característica clave de la fruta, las relaciones incrustadas serán marcadas como "a ser modificadas".

Artículo 3: Se debe permitir que se modifique el subconjunto de Li.

El subconjunto de Li no es eterno. Cuando aparece una nueva físico, o se descubre un nuevo caín de fenómenos, el subconjunto original de Li puede necesitar ser reorganizado. La enmienda sería añadir una nueva versión y no cubrir la versión anterior. La versión anterior está marcada "Comisión de Historia" y la nueva versión está marcada " Decisión actual".

Reglas incorporadas.

Regla uno: Las mismas dimensiones incrustadas.

Dentro de las mismas dimensiones, subconjunto de Li se puede incrustar libremente. Por ejemplo, en términos de dimensiones taxonómicas:

Programa de lactancia ⊃ _bio Espíritu ⊃ _bio Servicios Humanos ⊃ _bio Personal ⊃ _bio Wise

La vida basada en el carbono y la vida basada en el silicio también pertenecen al nido de homogeneidad. Comparten toda la vida de los fenómenos características (gravidad, autoorganización, evolución), excepto por una base material diferente. Son los dos nudos hermanos de la vida bajo el subconjunto de Li:

La vida. ⊃ _bio Carbon-based Life

La vida. ⊃ _bio Vida basada en silicona

Esta no es una relación interdimensional. Es una columna lateral fijada en la misma dimensión.

Regla II: Las intersecciones transversales están entrelazadas.

Cuando un objeto necesita estar situado en dos dimensiones completamente diferentes, se deben crear dos subconjuntos separados de Li, vinculados por hiperedge, que no pueden ser directamente incrustados. La marca de dimensiones se utiliza para distinguir entre cadenas.

Tomar el ejemplo de la Tierra:

Dimensiones geográficas:

texto

Universo observable. ⊃ _geo Double-Whale Synth ⊃ _Geo La Nicaia superestrella grupo ⊃ _Geo Group of Superstars ⊃ _geo Colonoids ⊃ _geo Milky Way ⊃ El brazo de Orión ⊃ _geo Gourd Belt ⊃ _geo burbujas locales ⊃ Nebulosa Benevolente ⊃ Geo Altyun ⊃ _geo sistema solar ⊃ _geo Moon System ⊃ _geo Earth

Dimensión planetaria:

texto

PHYSICAL ENTITY ⊃ objeto planetario ⊃ Planeta planetario ⊃ _ planetas de tipo planeta Tierra ⊃ _planet Earth

Las dos cadenas están en la línea. Se señalan a la misma entidad física (Tierra), pero los caminos de anclaje son completamente diferentes. Las dimensiones geográficas están contenidas espacialmente y las dimensiones planetarias se basan en características físicas. Los dos no pueden fusionarse en una sola jerarquía de árboles, y las referencias cruzadas deben hacerse a través de la conexión hiperedge.

Regla tres: La profundidad incorporada es relativa.

Lo mismo, en diferentes dimensiones, puede estar en diferentes profundidades de nido.

Tomar el ejemplo de la Tierra:

La Tierra es el subconjunto de Li de 15 pisos en dimensiones geográficas. → … → Tierra.

En dimensiones planetarias, la Tierra es el quinto paso de Li (ente física) → Objeto → Planeta → planetas parecidos a la Tierra → Tierra.

En términos de dimensiones biológicas, para localizar “el hombre sabio en la Tierra”, la Tierra es el 15o paso (geográfico) y la persona sabia es el 39o paso (biológico), que conecta a través de hiperedge para formar referencias cruzadas.

La profundidad incorporada no es un atributo del objeto. Es un atributo de la posición del objeto en una dimensión dada.

Regla IV: La incrustación no cambia el estado del onoteismo.

Si la Tierra es 15 o 5a en dimensiones geodimensionales o dimensiones planetarias, sigue siendo una cuestión, no una razón. Estos pasos sólo se organizan de manera racional, no una escalada introspectiva de las cosas. Las cosas siempre son cosas, y la razón siempre es correcta. La incrustación sólo tiene lugar a nivel de lógica y no altera el estado introspectivo del objeto.

## 12. Componentes del hipergrafo

### 12.1 Símbolos y relaciones básicas

El hipergrafo de la verdad se construye en un sistema de símbolos estricto. Los símbolos no son decoraciones, sino expresiones precisas de relaciones estructurales. Cualquier discusión sobre nodos, subconjunto de Li, hiperedge perderá el foco hasta que se defina un símbolo claro.

Esta sección define el símbolo básico del hipergrama de la verdad y las reglas para su uso.

Yo. Dos entidades básicas

Hay dos entidades básicas en la verdad hipergrafía: nodo y subconjunto de Li.

El nodo es el resultado de una operación discreta. El nodo de Fisibilidad representa una entidad física identificable independientemente en el dominio Entity. Un mapa del nodo PHYSICAL ENTITY. El nodo se genera por meta-mapper1.

Subset of Li es una colección de nodos formados por atribución. El subconjunto de Li en sí no es un nodo. Subconjunto de Li es cómo se organizan los nodos.

Relación del Nodo al Subconjunto de Li, con ∈ Show. Subconjunto de la relación de Li con subconjunto de Li, uso ⊆ / ⊃ Show.

II. ∈ : nodo pertenece al subconjunto de Li

∈ Significa que un nodo pertenece a un subconjunto de Li.

Formulario: Nodo ∈ No lo sé, subconjunto de li.

Ejemplo:

Apple. ∈ Fruta.

Gravity. ∈ Teoría de gravedad

Tierra. ∈ Sistema solar

∈ La izquierda debe ser el nodo. El derecho debe ser subconjunto de Li. La dirección no se puede revertir.

Error: Fruta ∈ Apple. Los frutos son subconjuntos de Li, las manzanas son nudos, en reversa.

III. ⊆ y ⊃ : nido entre subconjunto de Li

⊆ Significa que un subconjunto de Li es un subconjunto de otro subconjunto de Li.

⊃ Significa que un subconjunto de Li contiene otro subconjunto de Li.

Formulario: Subconjunto de Li ⊆ Padre de Li o padre de Li ⊃ Subconjunto de Li

Ejemplo:

Sistema solar ⊆ Galaxy

Galaxy ⊃ Sistema solar

Earth Moon System ⊆ Sistema solar ⊆ Galaxy

⊆ y ⊃ Ambos lados deben ser subconjuntos de Li. Ni un lado es el nodo y el otro lado es subconjunto de Li.

Miswriting: Galaxy ⊃ Sistema solar ∈ Tierra. El sistema solar aquí es subconjunto de Li, la Tierra es nodal. ∈ y ⊃ Mezclado en la misma cadena. La manera correcta es separarse: la Tierra. ∈ Sistema solar, sistema solar ⊆ Galaxy.

IV. Nodo, subconjunto de Li e hiperedge

Nodo: Generado por 1. Nodo de Fisibilidad con nodo teórico.

Subconjunto de Li: por nodo ∈ Formularios de atribución. Pase entre subconjunto de Li ⊆ / ⊃ Embedding.

Hyperedge: conecta múltiples nodos y etiqueta la plantilla de relación. Hyperedge no crea nuevos ganglios, pero puede generar nuevos nodos (después de la prueba). hiperedge conecta los nodos desde diferentes subconjuntos de Li, con diferentes dimensiones.

V. Regla sobre el uso de símbolos

|Símbolo|Relaciones|A la izquierda.|Cierto.|Ejemplo:|
|---|---|---|---|---|
|∈|Nodo pertenece al subconjunto de Li|Nodos|No lo sé, subconjunto de li.|Apple. ∈ Fruta.|
|⊆|Subset of Li contained in father subset of Li|No lo sé, subconjunto de li.|No lo sé, subconjunto de li.|Sistema solar ⊆ Galaxy|
|⊃|Padre subconjunto de Li contiene niños|No lo sé, subconjunto de li.|No lo sé, subconjunto de li.|Galaxy ⊃ Sistema solar|
|hiperedge.|N-Measure Connector|Node Set|Plantillas de relaciones|Las personas, las frutas, la alimentación, la nutrición, la excreción – comer y obtener nutrientes.|

VI. Anti-Circularity Inspection

Todas las relaciones de símbolo deben ser revisadas a través de la anticircuralidad. ∈ 、 ⊆ 、 ⊃ , hiperedge no crea un ciclo de anclaje completamente cerrado e inextraído.

Apple. ∈ Fruta, fruta. ∈ - Rompe.

Sistema solar ⊆ Galaxy. Galaxy. ⊆ Sistema solar: bloqueo.

Hyperedge se basa en la cadena para formar un anillo cerrado y ningún ancla exterior: bloqueado.

La relación es comprobada por la anticircuralidad para entrar en la cadena principal de razonamiento.

VII. Ubicación de esta sección en el hipergraph de la verdad

Esta sección define la sintaxis del símbolo de hipergrafía de la verdad. Secciones posteriores - Nodo de Fisibilidad, nodo teórico, hiperedge, plantilla de relación, subconjunto de Li - todos los sistemas de símbolo de uso definidos en esta sección.

### 12.2 Nodos de entidad física

El nodo de Fisibilidad es el tipo de ganglio más básico en el hipergrama de la verdad. Representa uno de los dominios PHYSICAL verificables públicamente. Los ganglios fisicales se dividen en dos subcategorías: nodo de entidad discreta y entidad procesal.

El sol es un nodo de entidad discreta. Apple es un nodo de entidad discreta. Una tabla es el nodo de entidad discreta. Un bosque es una entidad discreta. La Tierra es un nodo de entidad discreta. El cuerpo del observador es el nodo de entidad discreta.

Los ríos son nodos de entidad procesal. La música es un nodo de entidad procesal. El poder es un nodo de entidad procesal. La órbita planetaria es un nodo de entidad procesadora. Las ondas de gravedad son ganglios de entidad procesal.

El nodo de entidad discreta es generado por meta-mapper1. 1 No números, operaciones discretas. Marcará una PHYsicity desde el fondo continuo del dominio Entity, dándole una identidad de nodo independiente.

El nodo de entidad procesal es generado por el flujo meta-mapper. El flujo no es una operación discreta. Es una operación de etiqueta de proceso. Marca un proceso continuo indispersible como nodo de entidad procesal.

Yo. Estructura del nodo físico

Cada nódulo de física lleva la siguiente información:

ED: Sólo identificador global. Se utiliza para la recuperación de nodos cruzados, versión retroactiva y conexión hiperedge.

Nombre: Este nodo es significador válido en dominio simbólico. El nombre no es el nodo per se, sino sólo el índice del nodo en dominio simbólico. La misma física puede tener más de un nombre, pero sólo un EID.

Sendero de Anclaje: Este nodo es el camino de anclaje en el dominio Entity. Para la entidad discreta, el camino de anclaje es caín de fenómenos y consiste en eventos observados independientemente. Para el nodo de entidad procesal, el anclaje es una cadena de procesos que consiste en eventos observados independientemente, pero la relación entre los acontecimientos es una transición continua y no un salto adelante.

Triple: Tiempo de existencia, tiempo de observación, tiempo de decisión. No hay necesidad de uno. Para el nodo de entidad discreta, el tiempo de existencia puede ser un punto o intervalo de tiempo. Para el proceso de la intidad física, el tiempo de existencia debe ser un intervalo, no un punto de tiempo.

Existencia: Existiendo, inexistente, indeterminado. La salida de la inspección por presencia.

Número de versión: La versión histórica de la decisión sobre el nodo.

II. Relación del nodo físico al subconjunto de Li

Nodo de pase de gravedad ∈ atribuido al subconjunto de Li.

Apple. ∈ Fruta. Aquí la manzana es un nodo de entidad separada y el fruto es subconjunto de Li.

Ríos ∈ Agua. El río aquí es un nodo de entidad procesal, y el cuerpo de agua es subconjunto de Li.

Nodo de Fisibilidad per se no es subconjunto de Li. El nodo de Fisibilidad es miembro del Subconjunto de Li. Lo siento, subconjunto de Li. ⊆ / ⊃ Incrustado, nodo físico no participa en relaciones anidadas.

III. Generation of PHYSICAL ENTITY Nodes

La generación de entidad discreta sigue los siguientes procesos:

Paso 1: Separación. observador utiliza 1 para marcar la escasez desde el fondo.

Paso dos: Naming. observador asigna el nombre a ese nodo con un sistema de símbolos.

Paso tres: la corbata de los fenómenos. El observador registra la caina observable de los fenómenos en este nodo.

Paso 4: Timestamp binding. observador escribe sobre el tiempo de existencia, el tiempo de observación, el tiempo de determinación.

Paso 5: Pre-prueba anticircuralidad. Compruebe si la cadena de dependencia en este nodo forma un anillo cerrado.

Paso 6: Nodo escrito. Después de todos los cheques, el nodo está escrito a la verdad y se convierte en una entidad discreta.

La generación de nodos de producción procesal sigue los siguientes procesos:

Paso 1: Identificación del proceso. observador identifica un proceso continuo que se puede observar públicamente.

Paso 2: Comprobación de aplicabilidad profesional. El observador determina si el proceso puede ser separado sin perder su modo de existencia. Si es dispersión, el uso 1 es suficiente y Flow no se aplica. Si no puedes separarte, usa Flow.

Paso tres: Naming. observador asigna un nombre al proceso con un sistema de símbolos.

Paso 4: Encadenamiento del proceso. El observador registra el camino de transición continuo del proceso.

Paso 5: Timestamp binding. observador escribe tiempo, tiempo de observación, tiempo de decisión.

Paso 6: Pretesta de Anti-Circularidad. Compruebe si la cadena de dependencia del proceso forma un anillo cerrado.

Paso 7: Nodo escrito. Después de todos los cheques, el nodo está escrito a la verdad y se convierte en una entidad procesadora.

IV. Relación del nodo físico con el observador

El observador mismo es también el nodo de entidad discreta. usos de observadores (cuerpo, herramientas, instrumentos) para las observaciones. El observador no es un extraño. Todas las observaciones son observaciones.

Por lo tanto, el nodo físico no depende del observador y existe. Sin embargo, la entidad física entra en el hipergrafo de verdad y requiere que el observador realice un reconocimiento discreto o proceso, nombrando, anclando la vía vinculante y la fijación de tiempos. Ningún observador, intestidad física no entra en el espectro, pero la propia insuficiencia física existe todavía en el dominio de la Entidad.

V. Distinción entre el nodo de entidad física y el nodo de entidad teorética

El nodo de la física es la base. Un mapa del nodo PHYSICAL ENTITY.

Apple es un nodo de entidad discreta. El fruto es el nodo de entidad natural. Las manzanas no dependen de la fruta. Las frutas dependen de puntos discretos como manzanas, plátanos y fresas.

Los ríos son nodos de entidad procesal. “Herodinámica” es el nodo de la entidad teórica. Los ríos no existen en la hidrodinámica. Los mecánicos fluidos se basan en puntos de proceso como ríos, corrientes de gas, flujo de agua, etc.

El nodo de entidad discreta es generado por 1. El nodo de intidad física procesal es generado por Flow. Nodo por ∈ y Abst generation.

La física no necesita anclaje, es el punto de partida de anclarse. Pero cualquier proposición sobre el nodo físico necesita ser probado por anclaje. La propia Fisicidad existe en el dominio Entity, que es un hecho ontológico. Si la proposición "aplicación existe" es real, es una determinación intelectual que debe ser probada anclando.

VI. Límites del nodo físico

El nodo de Fisibilidad no contiene teoricidad. Es natural, no lo es. El nodo de Fisibilidad sólo representa la naturaleza física del dominio Entity.

El nodo de Fisibilidad no contiene símbolo puro. El símbolo puro no tiene un camino de acceso a la PHYsicity, no puede completar el anclaje y no puede convertirse en un nodo de PHYsicity.

El nodo de Fisibilidad no puede contener la físicoidad inacabada. Si no se ha observado una fisicalidad y no está ligada por el camino de anclaje, sólo puede ser marcado como una “potencial nueva entidad” en el canal pendiente y no puede entrar en la cadena principal de razonamiento.

La entidad procesal no puede separarse sin perder su esencia. Si un proceso puede ser separado sin perder su modo de existencia, no necesita Flujo, simplemente use 1. Flow se ocupa únicamente de procesos en curso donde la fragmentación pierde su modo de existencia.

La entidad procesal no puede ser una experiencia de primera persona. La primera persona describió la experiencia como un dominio observacional, que fue manejado por el canal independiente del dominio observacional. Flow sólo maneja procesos visibles públicamente en el dominio Entity. Flujo de conciencia, flujo emocional no está cubierto por Flujo.

Esta es la ubicación completa del nodo de entidad PHYsical: es el nodo más básico para el hipergrafo de verdad, generado por 1 o Flow, que transporta EID, nombre, camino de anclaje, tres tiempos de dólar, existencia y número de versión. Representa la entidad física del dominio Entity, que es el nodo de entidad natural y base de anclaje adherida a hiperedge.

### 12.3 Nodos de entidad teórica

El nodo de entidad natural es el nodo de mapa dibujado del nodo de entidad física en la verdad. Representa atributos, relaciones, categorías, mapas, reglas, estructuras. La gravedad es el nodo de entidad natural. La fruta es el nodo de entidad natural. La causa y el efecto es el nodo de naturalidad. La revolución es el nodo de entidad natural. Es lo mismo, es el mismo precio.

Nodo por Meta-mapper ∈ y Abst generation. ∈ Maps the PHysicity node to theoretic node. Apple. ∈ Fruta. Abst extrae un nuevo nodo de múltiples nodos. Abst (banana, manzana) → Fruta.

Yo. Estructura del nodo de entidad natural

Cada uno de los ganglios teóricos de intidad lleva la siguiente información:

ED: Sólo identificador global. El mismo sistema de marcación se comparte con el nodo PHysicity.

Nombre: Este nodo es significador válido en dominio simbólico.

Definiciones: condiciones de anclaje para este nodo y un resumen del camino a la prueba. La definición no es una descripción sino una regla de prueba ejecutable.

Dimensiones: las dimensiones del nodo. Hay varias dimensiones al nodo de la entidad natural.

Camino de anclaje: Cadena de fenómenos en la entidad PHYSICAL sobre la que depende este nodo. No hay camino de anclaje al nodo de teoricidad, no en la cadena principal del razonamiento.

Triple: Tiempo de existencia, tiempo de observación, tiempo de decisión.

Existencia: Existiendo, inexistente, indeterminado. La presencia del nodo de entidad natural es verificada por anclaje. No depende de la existencia de la entidad PHYSICAL, sino que depende de la entidad PHYSICAL para que la cadena de fenómenos sea independiente.

Número de versión: La versión histórica de la decisión sobre el nodo.

II. Relación del nodo de entidad natural con el subconjunto de Li

Nodo pasa por la entidad original ∈ atribuido al subconjunto de Li.

Gravity. ∈ Teoría de la gravedad. La gravedad aquí es el nodo de la entidad natural y la teoría de la gravedad es subconjunto de Li.

Revolución ∈ Tipo de cambio político. La revolución es el nodo de entidad natural, y el tipo de cambio político es subconjunto de Li.

Nodo per se no es subconjunto de Li. El nodo de la entidad original es miembro del subconjunto de Li. Lo siento, subconjunto de Li. ⊆ / ⊃ El nodo de intidad teorética y embebido no participa en las relaciones anidadas.

III. Generación del primer nodo

La generación de la naturaleza natural sigue los siguientes procesos:

Paso 1: captura de fenómenos. El observador observó la cadena de fenómenos del nodo PHysicity.

Paso dos: captura simbólica. El observador captura esta cadena de simbolismo, nombrandola como su entidad simbólica.

Paso 3: pruebas. Devolviendo la intestidad natural anclando de nuevo a la naturaleza original de los fenómenos. Si el anclaje tiene éxito, se valida Li node. Si el anclaje falla, se reduce al nodo de símbolo puro.

Paso 4: Pre-prueba de ananticircuralidad. Compruebe si la cadena de dependencia en este nodo forma un anillo cerrado.

Paso 5: La fijación de Timestamp. Escribir tiempo de existencia, tiempo de observación, tiempo de decisión.

Paso 6: Nodo escrito. Después de todos los cheques, escriba la verdad a la verdad y se convierta en la entidad natural.

Iv. Validación Li y Símbolo Seguro

Hay dos tipos de nodos: Li validada y símbolo seguro.

Validated Li Node: Carrying a retroactive entity path. La gravedad es validada Nodo Li debido a su impacto en los aterrizajes de manzana, órbitas planetarias, curvas de luz, etc. Fruta es validada Nodo Li porque está anclando manzanas, bananas, fresas y así sucesivamente. La revolución es el nodo Li validado porque está anclando en un acontecimiento histórico de opresión y resistencia.

Nodo de símbolo puro: falta de camino de entidad PHYSICAL. El unicornio es seguro nodo de símbolo, que no tiene efecto físico de los fenómenos. Hamlet es un nodo de símbolo seguro y él es autónomo sólo dentro del dominio simbólico. El cielo es un nodo de símbolo seguro que no puede completarse en el dominio Entity.

En la estructura del proyecto para el verdadero repositorio y el verdadero hipergrafo, sólo los nodos Li validados pueden entrar en la cadena principal de razonamiento. el nodo de símbolo puro es considerado ilegal y no entra en la estructura de mapas hipprop como un nodo. Pueden ser mantenidos en una base de datos externa como referencia de dominio simbólico, pero no están involucrados en la determinación del dominio de la Entidad.

V. Relación del nodo natural de la naturaleza con hiperedge

El nodo de intestidad natural es un objeto conectado. La hiperedge puede conectar el nodo de fisicalidad al nodo de teoricidad, o al nodo teórico.

Banana. ∈ Fruta, una hiperedge que conecta el nodo de fisicalidad “banana” y el nodo teórico “fruta”.

Fruta. ∧ La explotación, si es para tener sentido, debe construirse a través de dimensiones a través de un intermediario. Sin intermediario, esta combinación es ilegal.

Node no puede venir de mí negando otro nodo. El axioma anticircuraciado requiere que cada entidad regional tenga un camino de acceso independiente.

VI. Límites del nodo de entidad natural

El nodo no puede ser disfrazado como un nodo físico. La fruta no es una entidad física, es una entidad natural. Si trata de impersonar la entidad física, VE lo marcará como falso o indeterminado en el dominio Entity.

Nodo no puede estar sin anclar el camino. No hay camino de anclaje al nodo de teoricidad, no en la cadena principal del razonamiento.

No se puede incluir el nodo de formalidad. El símbolo puro no tiene cadena de fenómenos físicos, no puede completar el anclaje y no puede convertirse en un nodo Li validado.

Esta es la ubicación completa del nodo de entidad primaria: es un nodo de mapa extraído del nodo de entidad física por ∈ y la generación Abst, llevan EID, nombre, definición, dimensión, camino de anclaje, temporizador tridólar, estado existencial y número de versión. Se divide en nodo Li validado y nodo de símbolo puro. Sólo los nodos Li validados pueden entrar en la cadena principal de razonamiento.

### 12.4 Hiperedges como conectores N-ary

Hyperedge es el conector N-meta en el hipergrafo de la verdad que conecta múltiples nodos. Los gráficos normales sólo pueden ser de dos a dos, hiperedge permite que varios nodos estén conectados una vez y se indica una plantilla de relación válida.

La figura normal se estructura como nodo A - relación - nodo B. Sólo puede tratar con el dualismo.

La estructura del hipergrafo genuino es: nodos de conexión hiperedge {A, B, C, D, ...} y etiqueta una plantilla de relación. Puede manejar la relación del dólar N.

Yo. ¿Por qué necesitas hiperedge?

Porque las relaciones en el mundo real a menudo son multifacéticas.

“El hombre come fruta y recibe alimento de ella, luego excreta. La frase se refiere a cinco nodos: personas, frutas, alimentos, nutrición, excreción. No es un binario.

Si se utiliza el binario, debe dividirse en: humanos - comer - fruta; comer - producir - nutrición; nutrición - entrar - hombre; personas - excreción - desperdicio. Esto desgarrará una relación N-dollar completa en cuatro piezas, cada una de las cuales pierde todo su significado.

La función de hiperedge es empaquetar esta relación N-dollar una vez y preservar su integridad.

II. Estructura de hiperedge

Cada hiperedge lleva la siguiente información:

HEID: identificador global único.

Set de nodos: los nodos conectados se montan. El nodo puede ser un nodo de PHysicity, puede ser un nodo de aorticidad o se puede mezclar. Nodo de diferentes subconjuntos de Li, diferentes dimensiones.

Plantilla de relación: El tipo de relación del dólar N expresada en esta hiperedge. La plantilla de relación se selecciona de la biblioteca de plantilla definida en la sección 12.5, o generada por una relación abstracta alta.

Triple: Tiempo de existencia, tiempo de observación, tiempo de decisión. La validez de la hiperedge depende de si la ventana del nodo establecido existe con el tiempo.

Sendero de Acogida: elegir los fenómenos en los que depende la hiperedge. Sin anclaje hiperedge, sin acceso a la cadena principal de razonamiento.

Estado existente: válido, inválido, indeterminado.

Número de versión: versión de la historia de la sentencia de hiperedge.

III. La diferencia entre hiperedge y los lados ordinarios

|Dimensiones|Normal|hiperedge.|
|---|---|---|
|Nodos de conexión|2|N(N ≥ 2）|
|Capacidad de expresión|Relaciones binarias|N-dollar relationship|
|Estructura|Nodo - Lado - Nodo|Nodo Set-Hyperedge-Relationship Template|
|Si se necesitan ganglios intermedios|Necesidad (cuando rompen N-Men)|No lo necesito.|
|Sendero de anclaje|Por tu cuenta, anclando|hiperedge, anclaje|

Hyperedge no crea un nodo intermedio. Se conecta directamente a todos los nodos pertinentes y mantiene la integridad de las relaciones N-dollar.

IV. PARA LA LEGISLACIÓN DEL HYPEREGE

Para ser legal, la hiperedge debe cumplir las siguientes condiciones:

Condición 1: El conjunto de nodal está anclando. Todos los nodos conectados a hiperedge deben haber completado todo el anclaje. Si un nodo no está disponible, la hiperedge se marca como "a determinar".

Estado dos: La plantilla de relación es válida. Las plantillas de relaciones deben ser seleccionadas de una biblioteca de plantilla definida o generadas por relaciones abstractas elevadas, y no pueden inventarse sobre una base ad hoc.

Condición tres: camino de anclaje es trazable. Hyperedge debe llevar un camino rastreable. Sin anclaje hiperedge, sin acceso a la cadena principal de razonamiento.

Condición cuatro: temporizador compatible. La ventana del tiempo en la que los nodos se concentran en todos los nodos debe superponerse. Rey Qin. ∧ Internet no crea una hiperedge legal debido a la incompatibilidad del tiempo.

Estado 5: pasar por anticircuralidad pre-check. La cadena de dependencia hiperedge no puede formar un anillo cerrado.

V. Generación de hiperedge

La generación de hidrodge sigue los siguientes procesos:

Paso 1: Nodal set identified. observer identifies the nodes that need to be connected.

Paso 2: Selección de plantillas de relación. Seleccione de la biblioteca de plantillas o se genere por una relación abstracta alta.

Paso 3: Escribe la comprobación de compatibilidad. Las plantillas deben ser compatibles con el tipo de conjunto nodal.

Paso cuatro: el anclaje de la vía vinculante. Recordar la hiperedge depende de la caina de los fenómenos.

Paso 5: La fijación de Timestamp. Escribe la intersección de las ventanas del tiempo para todos los nodos, así como los tiempos de observación y decisión.

Paso 6: Pretesta de Anti-Circularidad. Comprueba si la cadena de dependencia de hiperedge forma un anillo cerrado.

Paso 7: Prueba de legitimación. Comprueba si el conjunto de nodos está anclado, si la plantilla de relación es válida, si se puede rastrear el camino de anclaje y si el tempo es compatible.

Paso 8: hiperedge escrito. Después de todos los cheques, la hiperedge está escrita a la verdad y se convierte en una hiperedge válida.

VI. HYPEREGE RELATIONSHIP TO ACCESS

Hyperedge &quot; Co-ed ∧ No es lo mismo.

La abstracción es una acción de generación: Abst. → Fruta. Genera un nuevo nodo de aorticidad de múltiples ganglios.

La hiperedge es una estructura conjuntiva: {hombre, fruta, alimentación, nutrición, excreción} – comer y adquirir nutrientes. No genera nuevos nodos, se conecta a los nodos ya existentes.

El acompañamiento puede crear nuevos nodos, la hiperedge sólo se conecta a los nodos existentes. El resultado de la combinación puede ser un conector a hiperedge. Hyperedge también puede generar una nueva fase después de las pruebas.

VII. Hyperedge 's modo de falla

No todos los nodesets han sido identificados como "a determinar", esperando que el anclaje sea reactivado después de la terminación.

La plantilla de relación es ilegal: la hiperedge está marcada como "illicit" y no entra en la cadena principal de razonamiento.

Perdiendo el camino de anclaje: la hiperedge está marcada como "no anclando hiperedge" y no entra en la cadena principal del razonamiento.

Incompatibilidad de los tiempos: hiperedge está marcado como "conflicto de tiempo" y no entra en la cadena principal de razonamiento.

Falló la circunscripción ananti: la hiperedge está marcada como "lógicamente inválida" y no entra en la cadena principal de razonamiento.

Nodeset contiene símbolo seguro: si la hiperedge está conectada con un nodo de símbolo puro, la hiperedge se marca como "con símbolo puro" y sólo puede ser utilizado internamente en el dominio simbólico sin entrar en la cadena principal de razonamiento del dominio Entity.

VIII. Ubicación del hiperedge en la verdad hipergraph

La hiperedge es una conexión estructural entre los nodos. No genera nuevos nodos, y no cambia el estado introspectivo de los nodos. Sólo es responsable de estructurar las relaciones entre múltiples nodos para que puedan ser consultados, razonados y revisados.

Hyperedge es un puente entre el subconjunto de Li. Conecta el nodo de PHysicity con nodo teórico, nodo teórico de diferentes dimensiones y múltiples ganglios dentro de la misma dimensión.

Hyperedge no crea un nuevo nivel introspectivo. Es sólo una conexión entre el subconjunto de Li. Las cosas siempre son cosas, y la razón siempre es correcta. Hyperedge es sólo una estructura de mapeo legítima entre ellos.

Esta es la ubicación completa de hiperedge: es un verdadero conector hipergraph N metre con HEID, conjunto nodal, plantilla de relación, temporizador tridollar, camino de anclaje, existencia y número de versión. No genera nuevos nodos, sólo se conecta a los nodos existentes. Es un puente entre el subconjunto de Li, una expresión estructurada de la relación del dólar N.

### 12.5 Plantillas de relacion

La plantilla de relación es el tipo de estructura que lleva con usted. Se establece qué relación existe entre el conjunto nodal de conexiones hiperedge. No hay relación con la hiperedge de la plantilla, sólo un conjunto de nodos sin sentido apilados.

La plantilla de relación no fue inventada libremente. Deben ser seleccionados de la biblioteca de plantillas de relación definida. Las plantillas en la biblioteca de plantillas se dividen en tres capas por nivel abstracto.

Yo. Relaciones metodológicas

La relación meta-lógica es el tipo de relación al nivel abstracto más alto. No dependen de ningún área específica y se aplican a todos los nodos.

Acquire ∧ ) : Conectar dos proposiciones para expresar “y”. P ∧ Q significa P y Q tanto como cierto.

Parsing ∨ ): Seleccione uno de varios nodos. A ∨ B.

Negativo ¬ ): Descargo de nodos o relaciones.

Inherencia (in) → ) : Crear un mapa direccional. A → B.

Equivalente (=): Bajo dimensiones específicas y temporizador, declarar que dos nodos apuntan a la misma entidad.

Resumen (Abstract): Dibuja nuevos nodos de aorticidad de múltiples ganglios. Abst (banana, manzana) → Fruta.

La relación meta-lógica es la plantilla más simplificada. No tienen información sobre el terreno, sólo reglas estructurales.

II. Relaciones abstractas

Las relaciones abstractas altas son el tipo de relación en la capa media. No vinculan un comportamiento específico, sino que llevan la dirección estructural general.

Pertenece a ( ∈ ): El nodo pertenece al subconjunto de Li. Apple. ∈ Fruta.

Mapa → ): Un nodo se mapea a otro nodo.

Caused by ⇒ Un evento llevó al otro.

Incluido (%1) ⊃ ): subconjunto de Li contiene subconjunto de Li.

El contacto (⊗) ocurre cuando dos nodos entran en contacto físico en el dominio Entity.

La entrada (↦) ocurre cuando un nodo entra en el interior de otro.

La generación ( cimiento) ocurre cuando un nodo genera otro.

Un nodo destruye al otro.

La acción (↝) ocurre cuando un nodo actúa sobre otro.

Las relaciones abstractas altas son plantillas básicas para la hiperedge interdimensional. No predeterminan áreas específicas, pero pueden llevar parámetros de condiciones y generar relaciones conductuales específicas.

III. Relaciones de comportamiento específicas

Las relaciones de comportamiento específicas son el tipo abstracto más bajo de relación. Se unen comportamientos específicos, generalmente no directamente en la biblioteca de plantillas, sino por "alta relación abstracta + condición + clase".

Comer = trabajar en + comestibles + entrar en el cuerpo

Beber = trabajar en + líquido + entrar en el cuerpo

Juega = Actúa en + Entretenimiento + Contacto no deseado

Conducir = trabajar en + vehículo + manipulación

Kick = Acto sobre + Objeto + Pie de Contacto

Tomar = activo en + objeto + mano agarrar

Las relaciones específicas no se pueden introducir como el primer nivel. Si cada acto específico se codifica duro en la biblioteca de plantillas, la biblioteca de plantillas se expandirá indefinidamente. Deben ser generados por relaciones abstractas elevadas.

IV. Plantilla de relaciones y relación hiperedge

Hyperedge lleva una plantilla de relación. La plantilla de relación especifica cómo se conecta al conjunto de nodos.

Ejemplo: [Hombre, Manzanas, Comer, Alimentar, Excresión] — Comer y recibir nutrición.

El nodo de esta hiperedge contiene cinco nodos. La plantilla de relación es “Comer y obtener nutrición”, que se genera por relaciones abstractas elevadas:

Comer = trabajar en + comestibles + entrar en el cuerpo

Nutrición de absorción = causa + absorción de energía

Excresión = causa + descarga de residuos

La plantilla de relación no es un nodo. La plantilla de relación es el atributo estructural de hiperedge. No participa en las pruebas de anclaje, pero su legitimidad depende de si se selecciona de la biblioteca de plantillas o puede ser generada por relaciones abstractas altas.

V. Condiciones legales para el modelo de relación

Para convertirse en una plantilla válida, la plantilla de relación debe satisfacer:

Condición 1: Seleccione de la biblioteca de plantillas o sea generado por una relación abstracta alta. No se puede inventar una nueva plantilla con carácter temporal.

Estado dos: La plantilla en sí no lleva la premisa de incoherencia. La estructura de la plantilla debe ser probada independientemente.

Condición III: Las plantillas son compatibles con el tipo de nodos fijados. Comer sólo puede servir comestibles, no piedras.

Condición 4: Las plantillas se revisan a través de la anticircuralidad. La cadena de dependencia de la plantilla no puede formar un anillo cerrado.

VI. Plantilla de relaciones y proceso de generación de hiperedge

Paso 1: Nodal set identified.

Paso 2: Selección de plantillas de relación. Seleccione de la biblioteca de plantillas o se genere por una relación abstracta alta.

Paso 3: Escribe la comprobación de compatibilidad. Las plantillas deben ser compatibles con el tipo de conjunto nodal.

Paso cuatro: el anclaje de la vía vinculante. Recordar la hiperedge depende de la caina de los fenómenos.

Paso 5: La fijación de Timestamp.

Paso 6: Pretesta de Anti-Circularidad.

Paso 7: Prueba de legitimación

Paso 8: hiperedge escrito.

La plantilla de relación es el esqueleto estructural de Hyperedge. Sin plantilla de relación, hiperedge es sólo un montón de nodos sin sentido apilados. Si usted tiene una plantilla de relación, hiperedge es capaz de expresar la relación del dólar N, para ser probado por anclas, para entrar en la cadena principal de razonamiento.

### 12.6 Jerarquías de Li y particiones ortogonales a través de dimensiones

El subconjunto de Li no está aislado. Pase entre subconjunto de Li ⊆ / ⊃ Forma una capa anida. Lo mismo puede dividirse en diferentes dimensiones por distintos subconjuntos de la cadena Li. Juntos, estas dos cosas -- las jerarquías y intersecciones multidimensionales -- conforman subconjunto de Li.

Yo. Subconjunto de la jerarquía de Li

Subconjunto de la jerarquía de Li incrustada, utilizada ⊆ / ⊃ Show.

Formulario: Subconjunto de Li ⊆ Padre de Li o padre de Li ⊃ Subconjunto de Li

Ejemplo:

Sistema solar ⊆ Galaxy ⊆ Es una galaxia.

Programa de lactancia ⊃ Los primates. ⊃ Sección de Recursos Humanos ⊃ Personal ⊃ Un hombre sabio.

Cada nido debe registrar el tiempo del subconjunto padre de Li, subconjunto hijo de Li, base de embedding e incrustación. La base incrustada debe ser rastreable - el niño de Li tiene las características del padre de padre. Los nidos sin soporte están marcados como "determinación pendiente".

II. La profundidad de nivel es relativa

El rango de subconjunto de Li no está fijo. El mismo subconjunto de Li, bajo diferentes coordenadas de anclaje, puede estar en diferentes profundidades del nido.

Tomar el ejemplo de la Tierra:

Dimensiones geográficas:

texto

Universo observable. ⊃ _Geo La Nicaia superestrella grupo ⊃ _Geo Group of Superstars ⊃ _geo Colonoids ⊃ _geo Milky Way ⊃ El brazo de Orión ⊃ _geo sistema solar ⊃ _geo Moon System ⊃ _geo Earth

La Tierra es 15 pasos subconjunto de Li en esta cadena.

Dimensiones planetarias

texto

PHYSICAL ENTITY ⊃ objeto planetario ⊃ Planeta planetario ⊃ _ planetas de tipo planeta Tierra ⊃ _planet Earth

La Tierra es el subconjunto del quinto paso de Li en esta cadena.

La misma Tierra, a diferentes dimensiones, está en diferentes profundidades de nido. Esto no es una contradicción; es la consecuencia lógica de la multidimensionalidad.

III. Yunción multidimensional

Cuando un objeto necesita estar situado en dos dimensiones completamente diferentes, se deben crear dos subconjuntos separados de Li, vinculados por hiperedge, que no pueden ser directamente incrustados.

Las dimensiones geográficas se basan en la inclusión espacial y las dimensiones planetarias se basan en características físicas. Los dos caminos son completamente diferentes y no pueden fusionarse en una sola jerarquía de árboles. Están conectados por hiperedge, formando referencias cruzadas.

La marca de dimensión [_geo,_planet] se utiliza para distinguir entre cadenas. Ningún encoders con etiquetas de dimensiones fallará en el tangente dimensional.

IV. Conectividad transversal e hiperedge

Subconjunto de Li capa incrustada en dimensiones no dimensionales. ⊆ / ⊃ Use sólo dentro de la misma dimensión. La conexión interdimensional tiene que ser completada por hiperedge.

Ejemplo: Tierra (Dimensiones geodimensionales 15) + hombre sabio (Bio-Stage 39) + Gravedad (Physico-Stage 8) → hiperedge. → Los sabios de la Tierra viven bajo gravedad.

Esta hiperedge conecta tres nodos de diferentes dimensiones de la cadena. La hiperedge no cambia el estado introspectivo del nodo, no crea un nuevo nido de capa. Hyperedge es sólo responsable de conectar nodos de diferentes dimensiones, indicando la plantilla de relación.

La hiperedge transversal debe llevar una etiqueta de dimensión indicando qué dimensiones se conecta y cuál es el camino intermedio.

V. Subset of Li Levels and Hyperedge Generation

El subconjunto de Li proporciona organización nodal estructurada. hiperedge proporciona conexiones de ganglios interdimensionales.

La generación de una entidad interdimensional sigue los siguientes procesos:

Paso uno: subconjunto completo de Li posicionamiento anidado en cada dimensión.

Paso 2: Conecte los nodos de diferentes dimensiones a través de la hiperedge.

Paso 3: Hyperedge produce una nueva fase a través del anclaje.

Paso 4: Nuevos nodos pasaron ∈ Pertenece a un subconjunto de Li.

Paso 5: Nuevos nodos a través ⊆ / ⊃ Incrustado en dimensiones.

Cada paso debe llevar un temporizador y un camino de anclaje.

VI. Distinción entre jerarquía e hiperedge

|Dimensiones|Layer Embedded (%2) ⊆ / ⊃ ）|hiperedge.|
|---|---|---|
|Conectar objetos|No estoy seguro si vas a ser capaz de hacer esto, subconjunto de Li y subconjunto de Li|Nodos y nodos|
|Ya sea para cruzar las dimensiones|Sí|Sí.|
|Ya sea para crear un nuevo nodo|Sí|Crea un nuevo nodo de intidad natural|
|Dirección|Unidirectional (sub) ⊆ Padre)|Multidirección (conexión en dólares)|
|Sendero de anclaje|Embedded basado en retroactivo|Carril de anclaje general trazable|

La jerarquía está verticalmente organizada. Hyperedge es una conexión horizontal. Los dos están del mismo lado, y juntos forman una estructura de truncheon.

VII. Anti-Circularity Inspection

El subconjunto de nivel Li no puede formar un anillo cerrado. A ⊆ B ⊆ C ⊆ Una bloqueada.

La hiperedge transversal no puede formar un anillo cerrado. Si la conexión hiperedge eventualmente se pasa por sí misma y no tiene ancla externa, está marcada como lógica inválida.

Tampoco es la jerarquía incrustada en una combinación de hiperedge. Toda la cadena está marcada como lógicamente inválida si hay una dependencia de bucle entre la capa anidando y la hiperedge.

Las jerarquías e hiperedges que son comprobadas por ananticircularidad se utilizan para entrar en la cadena principal de razonamiento.

Esta es la ubicación completa del subconjunto de Li donde la jerarquía se intersecte con múltiples dimensiones: subconjunto de Li por ⊆ / ⊃ Embedded in the same dimension, distinguishing between different dimensions chains by means of a dimension mark. La conexión interdimensional debe ser completada por hiperedge. La jerarquía proporciona estructuras verticales, y la hiperedge proporciona conectividad horizontal. Juntos, conforman el hipergrama de truncheon.

## 13. Meta-mapadoras y reglas de generación

### 13.1 Meta-mappers

Meta-mapper es el algoritmo menos generado para el verdadero hipergrafo. No son herramientas, no marcos, no modelos. Son los comandos de fondo que deben llamarse en cada paso del crecimiento del patrón ' s. Sin meta-mapper, el objeto no puede ser construido en nodos, un mapa no se puede crear entre los nodos, y la cartografía no puede introducir nuevas estructuras de las estructuras existentes.

Meta-mapador se divide en seis grupos: generador de nodos, generador de procesos, generador lógico, generador de relaciones, algoritmo de consolidación, algoritmo de unión. A continuación se presenta lo siguiente.

Yo. Node Generator

1: Diferencias

Estructura del formulario: 1 x) → `Node(x)`

Función: Marca cualquier objeto o lógica que pueda ser utilizado como “una entidad” como un nodo separado. No es un número matemático 1, no es el punto de partida de contar, pero la operación "dispersible" en sí mismo. La pregunta que contestó fue: “¿Hay algo aquí que pueda ser identificado solo? ”

Condición de anclaje: un objeto discreto debe ser capaz de estar situado en el dominio Entity. La entidad PHYSICAL tiene un camino de mapeo rastreable.

Ataduras temporales: Cada nodo discreto lleva el tiempo de existencia, el tiempo de observación, el tiempo de determinación.

El nodo no puede demostrarse ser nodo por "Yo soy yo." Su existencia debe apuntar a un esfuerzo externo.

Modo de explotación: Si el objeto no puede ser identificado independientemente, no puede convertirse en un nodo. Las particiones forzadas producen creaciones de dominio simbólico que no entran en la cadena principal de razonamiento.

∈ : generador atribuido

Estructura formativa: ∈ (x, S) → Atribución

Función: Nodo de mapa x al subconjunto de LiS. Apple. ∈ Fruta. Establece una relación de atribución entre nodos y clases. ∈ La relación de la atribución se genera (lados), no los ganglios.

Acondicionamiento: x debe haber completado la separación (a través de 1). S debe ser un subconjunto válido de Li, y x debe satisfacer todas las características de S de fenómenos.

La atribución lleva el timetamp. La ventana de tiempo en la que se establece la atribución, y la ventana de tiempo en la que existe el nodo de atribución, deben superponerse.

Control anticircuralidad: la atribución no puede ser circular. "Aplicaciones. ∈ Fruta, fruta. ∈ Apple ha sido bloqueado. La cadena de atribución debe ser trazada a por lo menos un nodo externo.

Modo de explotación: Si x no posee todas las características de S 'cadena de fenómenos, la atribución está marcada como 'no'. Parte de la atribución no es aceptada. Es totalmente o no.

Abst: Generador abstracto

Estructura formativa: Abst(x, y, ...) → Nodo de la intidad original

Función: Dibuja nuevos nodos de aorticidad de múltiples ganglios. Abst (banana, manzana, sandía) → Fruta. No es lógico. Es conceptualmente abstracto. Crea un nivel más alto de caín de fenómenos en las características compartidas por múltiples nodos.

Acondicionamiento de anclaje: La participación en los ganglios abstractos debe compartir por lo menos un caín detectable de fenómenos. El resultado abstracto tiene que volver a este fruto común de los fenómenos. No hay intercambio abstracto de fenómenos, reducido al símbolo puro.

Franquicia de la tensión: relación abstracta lleva el timetamp. La ventana de tiempo para todos los nodos participantes debe ser compatible.

Control anticircuralidad: El abstracto no puede formar un anillo cerrado. “A + B → C,C + D → "A" fue bloqueado.

Modo de explotación: Si el nodo participante no comparte caín de características de fenómenos, abstracto está marcado como “extracción ilegal”. Si los resultados abstractos no están disponibles, degradar al símbolo puro.

II. Generador de procesos

Flujo: Generador físico del proceso

Estructura formativa: `Flow(σ)` → `ProcessNode(σ)`

Función: Marcar el proceso continuo indisociable como un nodo físico de proceso. Ríos, música y poder son nodos de proceso.

Condiciones de anclaje: el proceso debe ser visible públicamente; debe tener tiempo para extenderse; no puede separarse sin perder su modo de existencia; debe ser revisado a través de la ananticircuralidad.

Tiempos de unión: el tiempo de existencia debe ser un intervalo, no un punto de tiempo.

Control anticirculidad: El proceso no puede definirse por sí mismo.

Modo de descontinuación: no sujeto a observación pública → Downgrade a la proposición del dominio observacional;dispersible → Usando uno simple; bucle → lógica inválida; ninguna elección de fenómenos → Diclina al símbolo puro.

Distinción del generador nodal: El generador de nodos maneja entidades discretas y marca independientemente identificables o físicos como nodos. Generador de procesos maneja un proceso continuo, marcando el proceso continuo no dispersible como un nodo físico del proceso. Los dos son complementarios y no sustitutos.

III. Generador lógico

∧ : Acquire

Estructura formativa: ∧ (P, Q) → Es una proposición.

Función: Conectar dos propuestas para expresar "y". P ∧ Q significa P y Q tanto como cierto. Está conectado a la proposición, no al nodo. "La manzana es roja". ∧ "La manzana es dulce."

Condiciones de anclaje: P y Q deben ser ambas proposiciones ancladoras. La combinación de los caminos de anclaje es una combinación de las vías de anclaje de P y Q.

Acoplamiento de Timestamp: Coleccionismo de carga. Las ventanas de tiempo existencial P y Q deben superponerse.

Inspección anticircuralidad: Co-opt no puede formar un anillo cerrado.

Modo de carga: Si P o Q no está anclando, la combinación se marca como 'a determinar'. Si P o Q es símbolo seguro, la combinación sólo se puede utilizar internamente en dominio simbólico.

¬ : Negativo

Estructura formativa: ¬ x) → `NegNode(x)`

Función: Genera un nodo fáctico negativo. ¬ ♪ Marte Life ♪ → No hay vida en Marte. Te permite crear nodos “no controlados”, nodos “no”.

Acondicionamiento: anclaje a la cadena de fenómenos "x no existe" o "x está excluido". El anclaje es un registro testable de "búsqueda no detectada" o "teóricamente imposible de existir".

Timestamp binding: niegue la relación con el tiempo de carga. Una ventana de tiempo que rechaza la creación debe superponerse con una ventana de tiempo que se registra o excluye.

Control anticirculabilidad: Negativo no se puede utilizar para la auto-probación. “x no existe porque no existe” está bloqueado.

Modo inválido: Si "x no existe" no se puede encontrar, el nodo negativo está marcado como "indeterminado".

IV. Generador de relaciones

→ : Insulado/causal

Estructura formativa: → (A, B) → `Implication(A, B)`

Función: Crear un mapa direccional entre los nodos. A → B. No es causalidad, es orientación del mapa. Se utilizó para establecer una cadena legítima de “por causa de A, por lo que B”. Esta es la cadena ARFT Dynamics. → Deseo. → Control → El generador central de entropía.

Condiciones de anclaje: A y B deben ser completados de anclaje. La cadena del catéter debe ser trazada de nuevo a un punto de partida externo.

Armario: Una ventana de presencia debe ser anterior o igual a B.

Control anticircuralidad: La cadena de conducta no puede cerrarse. “A → B → C → "A" fue bloqueado.

Modo de carga: Si Un indeterminado, toda la cadena de empuje está marcada como indeterminada. Si B no tiene una caina visible de fenómenos de conexión con A, la extrapolación está marcada como "no anclando la extrapolación".

∨ : Parsing

Estructura formativa: ∨ (A, B) → `ChoiceSpace(A, B)`

Función: Genera el espacio de selección o rama de la posibilidad. A ∨ B indica que A y B tienen por lo menos una configuración. Le permite expresar las múltiples posibilidades de "AA" permitiendo anti-AA."

Condición de anclaje: Todas las ramas deben tener la posibilidad de anclaje en el dominio Entity. No podía contener la rama de símbolo segura.

Coacción de Timestamp: paresing relación port timetamp. La ventana temporal para la existencia de todas las ramas debe ser compatible.

Control anticircuralidad: El análisis no puede crear un anillo cerrado.

Modo inválido: Si una rama no puede acceder, la rama está marcada como "indeterminada", pero la otra rama sigue siendo válida.

V. Cuentas consolidadas

= Equivalente

Estructura formada: =(x, y, R, T) → Contraparte verificable

Función: Declaración de dos nodos a la misma entidad bajo dimensiones y tiempos especificados. Se utiliza para consolidar los ganglios redundantes y prevenir la expansión de los nodos de espectro.

Condiciones de anclaje: x y y ambos deben ser completados anclando. Las relaciones equitativas deben ser capaces de un examen bidireccional: x habilitación de fenómenos, y permitiendo el retorno de x.

La fijación de Timestamp: la relación de valor igual lleva el timetamp. La ventana de tiempo donde se establece el precio igual debe estar en una intersección de las ventanas X y y time.

Control anticircuralidad: Las relaciones equitativas no se pueden utilizar para la auto-probación.

Modo de explotación: Si uno de los anclajes de dos vías falla, la equivalencia está marcada como "equivalente local dimensional" y se establece sólo en esa dimensión exitosa.

VI. Algoritmos constraint

Timestamp

Función: Las propiedades que todas las acciones generadoras deben llevar. No timestamp mapa, no reconocido como un mapa válido.

Las reglas vinculantes: Cada meta-mapador debe escribir simultáneamente al tiempo de existencia, observación y determinación cuando genera nodo, atribución, abstracción, coacción, negación, extrapolación, análisis, equivalencia. Tres pavos sin uno.

Modo inválido: Mapa de los tiempos perdidos, no entres en la verdad y no entres en la cadena principal del razonamiento.

Anti-Circularidad

Función: Todas las dependencias deben pasar un pre-check. No mapear a través de la anticirculabilidad, no entrar en la cadena principal del razonamiento.

Reglas de comprobación: Retrospectar la cadena de dependencia y estructuras de apoyo traza de una capa a otra. Si la cadena de dependencia se señala en última instancia y forma un anillo cerrado, compruebe si al menos un nodo en el ciclo puede ser rastreado a una entidad externa. Si existe, comprueba comprobando; si no existe, la etiqueta es lógicamente inválida.

Modo de explotación: Un ciclo completamente cerrado sin ancla exterior está marcado como lógica inválida y no entra en la cadena principal de razonamiento.

VII. Lista completa MEta-mapper

|Meta-mapper|Tipo|Funciones|Condiciones previas|
|---|---|---|---|
|1|Node Generator|Entidad dispersa como nodo|Identificación independiente|
|∈|Attribution Generator|Crear nodo y subconjunto de Li|Nodo desconectado|
|Abst|Abstract Generator|Nueva extracción de múltiples nodos|compatibilidad de carácter de los fenómenos|
|∧|Generador lógico|Ventajas (AND)|Es una proposición.|
|¬|Generador lógico|Negativo (NOT)|El objeto está anclando|
|→|Generador de relaciones|Cartografía causal/drive (IF-THEN)|La cadena de dependencia es rastreable.|
|∨|Generador de relaciones|Diagnóstico/Espacio de Selección|Es una posibilidad.|
|=|Merge Counts|Declaración de Equivalencia, Merge Node|- Sí, sí.|
|Timestamp|Constraint Accounter|Ajustar todas las acciones generadas|Tres dólares, horario completo.|
|Anti-Circularidad|Constraint Accounter|Ciclo sin ancla interrumpir|La cadena de dependencia es rastreable.|
|Flow|Generador de relaciones|Marcar proceso continuo indisociable|Publicly observed, time-limited, non-dispersible.|

Los once algoritmos son la generación de comandos completa establecida para la versión actual del hipergrama de la verdad. Cualquier nuevo nodo, nuevo mapa, nuevo hiperedge, nuevo subconjunto de Li debe ser generado por uno o más de estos once algoritmos. No hay excepciones a la versión actual. La lista de meta-mapper es un conjunto completo de versiones, no un conjunto cerrado de conversiones cruzadas. Nuevo meta-mapador introducido a través del Proceso de Enmienda Fronteriza de la Sección 9.3.

Meta-mapper es el comando que genera, pero no es incondicional. Toda generación de acción debe estar sujeta a legalidad. Si no se aprueba la restricción, el resultado de la creación está marcado como “determinado” o “lógicamente inválido” y no entra en la cadena principal del razonamiento.

### 13.2 Limitaciones en generación válida

Meta-mapper es el comando que genera, pero no es incondicional. Toda generación de acción debe estar sujeta a legalidad. Si no se aprueba la restricción, el resultado de la creación está marcado como “determinado” o “lógicamente inválido” y no entra en la cadena principal del razonamiento.

Este capítulo define la lógica del período de construcción para el hipergrafo de la verdad. Cuando el mapa está terminado, estas limitaciones se reclinan y son reemplazadas por la lógica. La verificación de validez del período de construcción no aparece en la cadena principal de razonamiento en el momento de correr.

Yo. Distinción entre datos y Li validada

La verdad es que no quieres registrar datos. Sólo grabó Li validada.

Los datos son una descripción del fenómeno. Li validada es la extracción estructura de fenómenos.

Por ejemplo, “revolución”:

“La Revolución Francesa tuvo lugar en 1789” es la figura.

La “captura de la prisión de Bastille” son los datos.

“Revolución = opresión + respuesta a la opresión, en forma de resistencia” es Validated Li.

La Li validada puede estar anclando. El camino incluye la resistencia de los prisioneros contra los guardias de prisiones, la resistencia de los empleados contra el jefe, la invención inventora de aviones contra la gravedad y la satisfacción histórica con la "presión". → Respuesta → @Stander: Lo siento, pero no sé qué estás haciendo.

La Li validada puede ser perjurada. Si una revolución sin opresión y resistencia se encuentra en el dominio Entity, entonces Validated Li es degradado a “pendiente juicio” o “justificación ilegal”. No se han encontrado reversales en la ventana del tiempo actual.

La Li validada puede abrumar ejemplos conocidos. La Revolución Francesa, la Revolución de Octubre, la Revolución Sinha y otros acontecimientos históricos se han reunido con “presión”. → Respuesta → La estructura de la Resistencia, por lo que puede ser registrada como un subconjunto revolucionario de Li 's validada Li.

Los datos son ilimitados. Li validada está limitada en cualquier ventana de tiempo. Los datos permanecen en una base de datos externa como mina. Li validada entra en el hipergrafo de la verdad como el nodo de la cadena principal del razonamiento.

El primer cheque para generar acción: ¿el resultado constituye Li validada? Si son solo datos, no entres en el hipergrafo de la verdad. Si es extracción estructural de fenómenos, ingrese una inspección de unión posterior.

II. Nodo anclando prefijo

Cualquier acción generadora que el nodo de la cual participar debe haber completado el anclaje. Nodos no se pueden generar sin anclaje.

Apple no está funcionando. → Apple. ∈ Las frutas están marcadas como “se determinarán”.

Appleachoring completa → Apple. ∈ Los frutos entran en la prueba de legitimidad.

Esta limitación se aplica a todas las acciones de generación. No hay excepciones.

III. Compatibilidad con Timestamp

Todos los nodos involucrados en la generación de la acción deben superponerse con su ventana temporal.

Rey Qin. ∈ Emperador. El Emperador Qin existió 259 a.C. – 210 a.C., y el sistema imperial existía 221 a.C. hasta el día de hoy. El solapamiento es 221 B.C. – hace 210 años. Paso.

Rey Qin. → Internet. El Emperador Qin murió en 210 a.C., y el Internet comenzó en el siglo XX. No hay solapamiento. Bloqueado.

La comprobación de compatibilidad de los tiempos es precisamente para la ventana del tiempo donde existe una PHYsicity participante. anclando la ventana del tiempo de la naturaleza natural no participa en las comprobaciones de compatibilidad, sino sólo en los registros de versiones. La entidad original puede ser identificada como historia de fenómenos antes de su nombre.

Generación incompatible de tiempos, marcada como "conflicto temporal".

IV. Dimension Compatibilidad e Intermediarios Interdimensionales

Generando acciones dentro de las mismas dimensiones, ejecutadas directamente. La acción para generar interdimensionalidad debe ser hecha por un intermediario.

Ejemplo de homogeneidad:

Apple. ∈ Fruta. Las manzanas y las frutas están en el nivel de taxonomía. Aplicación directa.

Ejemplo de dimensión transversal:

Fruta. → Explotación. Los frutos son biodimensionales y explotados en dimensiones sociales. No se puede generar directamente. Es necesario adoptar un intermediario: “Explotación del trabajo en la cadena de industrias frutales”. Las intervenciones tienen éxito sólo después de que se permita la hiperedge interdimensional.

La legitimidad de un intermediario no proviene de otro intermediario. El intermediario es un caín de fenómenos que pueden permanecer en una dimensión per se, o su interdimensionalidad ha sido demostrada a través de su propio camino anchoron. La legitimidad del corredor se deriva de su trayectoria de habilidad, no de la autenticación recursiva.

Las únicas pruebas son si el intermediario está anclando, si tiene cadena de fenómenos, ya sea que lleva un timetamp, y no si el intermediario se genera a partir de una dimensión interdimensional.

La generación transversal sin intermediario está marcada como "generación dimensional ilegal".

V. Anti-Circularity Inspection

La cadena de dependencia que genera acción no puede formar un anillo cerrado.

Apple. ∈ Fruta, fruta. ∈ Apple. Bloqueado.

A → B,B → C,C → A. Bloqueado.

Control anticircuralidad para comenzar antes de generar acción. El resultado está escrito a la verdad sólo después de que haya sido aprobado.

VI. Sendero de anclaje retroactivo

Cualquier acción de generación debe llevar un camino de anclaje retroactivo. sendero de anclaje apunta a la naturaleza de los fenómenos.

Apple. ∈ Frutas. Sendero de anclaje: cadena de manzanas de fenómenos (comer, fruta vegetal, semilla).

Gravity. ∈ Teoría de la gravedad. Sendero de anclaje: Manzana Landing, Planeta Orbital, Ligera Curva.

Revolución = opresión + respuesta + resistencia. Sendero anclado: Los presos resisten a los guardias de prisiones, los empleados resisten a los empleadores, los inventores confrontan la gravedad.

Ninguna generación de vías ancladoras, marcada como "ninguna generación de anclaje", no entra en la cadena principal de razonamiento.

VII. Prioridad de contra-espectáculo

La generación se reduce si el resultado se encuentra en el dominio Entity.

Revolución = opresión + respuesta + resistencia. Si una revolución sin opresión y resistencia se encuentra en el dominio Entity, será degradada.

Los contra-ejemplos tienen precedencia sobre la autoconformidad interna. Un resultado de generación puede ser perfectamente cómodo en el dominio simbólico, pero se reduce a "pendiendo del juicio" o "un razonamiento ilegal" mientras un ejemplo inverso se encuentra en el dominio de la Entidad.

VIII. Orden de aplicación de la obligación

Las limitaciones no son paralelas, se llevan a cabo secuencialmente:

Paso 1: Distinción entre datos y Li validada.

Paso dos: nodo anclando pre-check.

Paso 3: Verificación de compatibilidad con Timestamp.

Paso 4: Verificación de la validez. La dimensión interdimensional activa las leyes de intermediación.

Paso 5: Control anticircural.

Paso seis: camino de anclaje se puede rastrear.

Paso 7: Contra-ejemplos.

Se aprueban los siete pasos, y el resultado está escrito en verdad, convirtiéndose en nodo legal, afiliación legal, relación legal o hiperedge legal.

Ninguno de los siete pasos es aprobado, y el resultado de la generación está marcado como un fallo correspondiente y no entra en la cadena principal de razonamiento.

### 13.3 Generación transversal

La generación interdimensional es el proceso de conectar el nodo de diferentes dimensiones a través de un canal intermedio de fenómenos para generar una nueva entidad antropológica. No es una simple conexión de hiperedge, crea nuevos nodos.

Yo. Por qué es necesaria la generación transversal

Nodo dentro de las mismas dimensiones, a través ∈ y ⊆ / ⊃ Organización. Genera dentro de las mismas dimensiones, ejecutadas directamente.

Pero en realidad, a menudo surgen nuevas ideas en la intersección de diferentes dimensiones.

Las manzanas son nodos de dimensiones biológicas. Los trabajadores son nodos de la dimensión social. Elija es el nodo de la dimensión de acción. Las tres cruces, creando el Apple Picker.

La Tierra es un nodo geodimensional. El hombre sabio es el nodo de dimensión biológica. La gravedad es el nodo de dimensión física. Los tres se intersectan, produciendo “los sabios de la Tierra viven bajo gravedad”.

La fruta es el nodo de dimensión biológica. La explotación es un nodo de dimensiones sociales. Los dos intersectos, que resultan en “explotación de trabajo en la cadena frutal”.

Estas nuevas ideas, no cualquier dimensión puede ser generada solo. Se levantan en la intersección de las dimensiones. La generación interdimensional es el mecanismo para abordar esas cuestiones intersectoriales.

II. Estructuras generadas a través de dimensiones

Estructura formada generada a través de las dimensiones:

texto

Dimension Un nodo + dimensión B nodo +... + cadena intermediaria de fenómenos → Intity transversal

Las medias de los fenómenos son el núcleo. Sin un intermediario, la generación interdimensional es una fusión ilegal.

El intermediario mismo es un caín de fenómenos. Toca dos o más dimensiones al mismo tiempo. Su legitimidad proviene de su propio camino de anclaje, no de la autenticación recursiva.

En el caso de Apple Pickers:

Nodo 1: Manzana (dimensión biodimensional).

Nodo 2: Trabajadores (Dimensiones sociales).

Nodo 3: Elegir (dimensionalidad de acción).

Cadena de fenómenos: Una persona quita manzanas de un árbol con su mano y las pone en un recipiente.

Resultado: Picker de Apple (nodo de naturaleza transversal).

¿El intermediario, cadena de fenómenos, es el "picking" en sí mismo una sola dimensión? No. También se refiere a la dimensión biológica (elementos), las dimensiones sociales (trabajadores) y las dimensiones de acción (picking). Es una cruz-dimensional en sí misma. Pero su dimensión transversal se deriva de su camino de anclaje - puede ser observado directamente, probado públicamente y portador de temporizador. No necesita otro corredor para probar que es transversal.

III. Requisitos de legitimidad para la generación interdimensional

Para que la generación transversal sea legal, se deben cumplir las siguientes condiciones:

Condición uno: Los nodos participantes están anclando. Todos los nodos participantes deben haber completado el anclaje.

Estado dos: mediador medio de fenómenos ya anclados. El intermediario tiene que llevar un camino de acceso trazable. No hay intermediario para anclar el camino, no está disponible.

Condición tres: conexiones intermedias de al menos dos dimensiones. El intermediario debe tocar al menos dos dimensiones de fenómenos simultáneamente. Las intervenciones que tocan sólo una sola dimensión no se pueden utilizar para la generación interdimensional.

Estado 4: Generar resultados con etiquetas de dimensión. El nodo de entidad interdimensional recién generado debe marcar la dimensión de su conexión.

Condición cinco: Los resultados de la generación se revisan a través de la anticircuralidad. La cadena de dependencia generada a través de las dimensiones no puede formar un anillo cerrado.

Estado 6: El resultado de la producción puede ser revisado independientemente. Cualquier sujeto independiente puede reevaluar una generación interdimensional a lo largo del camino de anclaje del intermediario y confirmar que los resultados son consistentes.

IV. Relación entre generación transversal e hiperedge

La generación interdimensional produce un nuevo nodo. hiperedge se conecta a un nodo existente.

Generación transversal: {Apple, Worker, Pick} + Broker → Apple picker (nuevo nodo).

Hyperedge {apple picker, exploitation} — basado en la explotación laboral— un hiperedge que conecta los nodos existentes.

El resultado generado por la dimensión transversal puede ser un conector a hiperedge. Hyperedge también puede generar una nueva fase después de las pruebas.

Los dos son complementarios: la generación interdimensional es responsable de extraer nuevas ideas de diferentes dimensiones. hiperedge es responsable de conectar los nodos existentes para expresar las relaciones N-dollar.

V. Modo abrumador de generación interdimensional

No todos los nodos participantes: Generar está marcado como "se determinará".

Los intermediarios no están disponibles: Genera como "ningún corredor de anclaje" y no entra en la cadena principal de razonamiento.

El intermediario sólo toca una sola dimensión: la generación está marcada como "generación interdimensional ilegal".

No podía crear anclaje: Generar marcado "no anclaje" y rebajado a símbolo puro.

Falló la anticirculabilidad: las generaciones están marcadas como "válidas lógicas".

VI. Diferenciación de la generación transversal durante periodos de construcción y funcionamiento

Durante el período de construcción, la generación interdimensional requiere una ejecución visible de las condiciones legales antes mencionadas.

El nodo interdimensional ya existe después de que el espectro termine anclando. VEAI no necesita re-examinar la generación transversal cuando se ejecuta. Sólo tiene que pasar por los nodos existentes y la hiperedge.

Pero si el patrón necesita crecer - cuando se encuentra con una nueva coro de fenómenos, usted necesita generar un nuevo nodo interdimensional - la condición de validez para el período de construcción será reiniciada.

Esta es la doble identidad generada a través de las dimensiones: es un mecanismo para generar períodos de construcción y para crecer cuando se producen nuevos fenómenos durante los períodos operativos.

VII. Relación de la generación transversal con el camino de primera generación

El camino de primera generación (13.4) se ocupa de la creación de nuevos subconjuntos de Li desde cero cuando ya hay validado Li incapaz de cubrir nuevos fenómenos.

La generación transversal es un caso especial en el que ocurren nuevos fenómenos en la intersección de múltiples dimensiones, requiriendo que los intermediarios se conecten.

El camino de primera generación es más común. La generación transversal es su aplicación específica en una intersección multidimensional.

### 13.4 Generación de los primeros principios

El primer camino de generación sexual es el mecanismo para generar una nueva Li validada desde cero cuando existe Li validada no puede cubrir nuevos fenómenos. No es una combinación de lo que es correcto, o una extensión de lo que ya existe. Captura nuevo caín de fenómenos directamente desde el dominio Entity, lo convierte en Li validada y luego incorpora el hipergrama de la verdad.

Yo. Cuando se requiere una primera generación de sexo

Tres escenarios desencadenan la primera generación:

Escenario uno: aparece una nueva capa de fenómenos. El observador captura un caín de fenómenos que no está cubierto por Li validada. Por ejemplo, en el fondo del mar se observa un ecosistema que no depende de la cooperación ligera.

Escenario dos: El subconjunto de Li ha sido revertido. Li ya validada ha sido falsamente identificada como una nueva víctima de fenómenos en el dominio Entity. Por ejemplo, el descubrimiento de una “presión” que no experimenta → Represión de la revolución estructural.

Escenario III: La tridimensionalidad produce nuevos nodos. El nodo de diferentes dimensiones está conectado a través de un intermediario para generar nuevos subconjuntos de Li que ya no pueden ser cubiertos por la entidad original. Por ejemplo, “Los recolectores de ocupación se basan en la explotación laboral” de la intersección de las dimensiones biológicas y sociales.

Los tres casos señalan lo mismo: las estructuras existentes no cubren el nuevo caín de fenómenos y necesitan generar una nueva Li validada desde cero.

II. Pasos para la generación de primer nivel

La primera generación sigue seis pasos.

Paso 1: captura de fenómenos.

El observador captura una caina observable, repetible y verificable de fenómenos del dominio Entity. Caín de fenómenos consiste en eventos observados independientemente.

Caín de fenómenos debe llevar los registros originales: tiempo de observación, herramientas de observación, condiciones de observación, descripción de la repetición.

Paso 2: Se determinará para refinar.

El observador captura esta cadena de fenómenos con un sistema de símbolos, extrayéndola para una decisión.

La lógica pendiente no es concluyente. Es un candidato a Li validada. Debe aclararse: afirma ser una cadena de fenómenos, trata de explicar lo que es y cuáles son sus condiciones fronterizas.

Paso 3: pruebas.

Anclando de nuevo a la elección original de los fenómenos. La prueba es si la decisión se puede mapear claramente en cadena de fenómenos.

Anchoring tuvo éxito en el siguiente paso. anclaje falló, a la espera de una decisión de rebajarlo al símbolo puro y no entrar en la cadena principal de razonamiento.

Paso 4: Pre-prueba de ananticircuralidad.

Compruebe si la cadena de dependencia a determinar forma un anillo cerrado. Si la cadena de dependencia está completamente cerrada y no tiene achor externo, marque como "válido lógico". Si hay al menos uno fuera de la escuela, pase el pre-check.

Paso 5: La fijación de Timestamp.

Escribir tres vecestamp de dólares: tiempo de existencia (cadena de la ventana del tiempo de los fenómenos), tiempo de observación (cadena de fenómenos que se observan y nombran), tiempo de determinación (el momento en que esta decisión tiene lugar).

Paso 6: Generación validada de Li.

Después de todo esto, la decisión pendiente se convirtió a Li validada, escrita en la verdad en la cadena principal de razonamiento.

III. Distinción entre la generación primaria y extrapolacional

La generación de extrapolación comienza con la Li validada existente y genera una nueva Li validada a través del meta-mapper. Se basa en nodos establecidos.

La primera generación de sexo comienza desde el dominio Entity y captura directamente la nueva cadena de fenómenos. No depende de Li ya validada.

La generación de extrapolación está arriba abajo. La primera generación de sexo está en el fondo.

Los dos se complementan entre sí: extrapolar la expansión de las estructuras existentes para generar tratamiento, y primero generar la introducción de nuevas estructuras para el procesamiento.

IV. Condiciones cualitativas para la primera generación

Para que se genere legalmente, deben cumplirse las siguientes condiciones:

Condición uno: cadena de fenómenos propicios. La cadena de fenómenos debe llevar registros de observación verificables públicamente.

Condición 2: No hay ambigüedad que determinar. La lógica pendiente debe ser capaz de trazar la cadena de fenómenos sin prejuicio.

Condición tres: anticircuralidad a través. Las dependencias no están completamente cerradas y no tienen acceso externo.

Condición cuatro: Timestamp completo. Tres pavos sin uno.

Estado 5: sujeto a revisión independiente. Cualquier sujeto independiente puede reevaluar una primera generación a lo largo de los registros de observación de la cadena de fenómenos y confirmar que los resultados son consistentes.

V. Distinción entre la generación primaria durante la construcción y el tiempo de ejecución

Durante el período de construcción, la primera generación sexual es el principal mecanismo de crecimiento para subconjunto de Li. Un gran número de nueva Li validada fue introducida desde el dominio Entity a través del primer camino de generación sexual.

La primera generación sexual ya no es normal después de que el mapeo esté completo. La mayoría de los fenómenos comunes se han cubierto. Sin embargo, todavía puede surgir un nuevo caín de fenómenos y la primera generación aún debe mantenerse.

La primera generación del período de ejecución es mucho menos frecuente que el período de construcción, pero el mecanismo sigue sin cambios.

VI. Modo ineficaz de la generación primaria

Caín de fenómenos no pueden permitirse: Generadores marcados como "indeterminados", en espera de la determinación de permanecer en el canal pendiente.

Hay una ambigüedad por determinar: la generación está marcada como “injustificada” y no entra en la cadena principal de razonamiento.

Falló la anticirculabilidad: las generaciones están marcadas como "válidas lógicas".

Timestamp incomplete: Genera "timestamp missing" y no entra en la verdad.

Falta de revisión independiente: Generar marcado como “fallo de revisión” y rebajado a “se determinará”.

VII. Relación entre la generación de sexo primario y la cadena de fenómenos

El primer sexo es el único punto de entrada. No hay primer sexo sin cadena de fenómenos.

Caín de fenómenos no es datos. Los datos son el registro original del fenómeno. Quiero decir, tal vez de fenómenos es un enlace de eventos probado públicamente.

La primera generación sexual no es un resumen del patrón de los datos. Está extrayendo estructuras de la cadena de fenómenos. El resumen es estadístico y la primera generación es estructural.

Caín de fenómenos debe ser repetible, retroactivo, verificable. Caín no repetible de fenómenos, sólo entra en el dominio observacional y no entra en la determinación del dominio Entity.

### 13.5 Dependencia sobre anclaje y suspensión del juicio

Indeterminado no es una cosa que se difunda. Es una etiqueta de estado. La producción de la acción generadora no puede completarse cuando no se dispone de una entrada que contenga nudos de anclaje. No es sexo indeterminado en la extensión, sino dependencias ancladoras.

Yo. Dos indeterminados

Indeterminado se divide en dos tipos, correspondientes a diferentes causas y tratamientos diferentes.

Tipo I: anclaje falló.

La entidad a la que se refiere la proposición no puede ser sometida por anclaje o no tiene una caina de fenómenos verificable públicamente. Por ejemplo: “El rey francés hoy es calvo. “El rey francés es una entidad que no existe en el dominio de la Entidad, y no puede establecer una relación. Esto está estructurado.

Tipo II: Suspendido.

El título es apoyado por la proposición de fenómenos y puede ser extrapolado de Li validada ya existente, pero la condición actual de la observación del dominio de la Entidad no se puede determinar completamente. No puede ser juzgado como verdadero o falso. Sólo puede suspenderse. Por ejemplo, en 1880, “la velocidad de la luz sigue siendo constante”. La proposición no podría estar directamente anclando en el dominio de entonces Entidad, pero estaba anacrónica en el grupo de ecuación de Maxwell, la transformación de Lorenz y los resultados cero del experimento que se desplazó demasiado lejos. No es dominio simbólico vacío, está suspendido de Validated Li.

Diferencias básicas entre los dos:

|Dimensión|Anclaje fallido|juicio suspendido|
|---|---|---|
|Ancla|No se puede establecer|Establecido en Li validada|
|Cadena de fenómenos|Absentimiento|presentes, condiciones de observación incompletas|
|Cadena de referencia|Ninguno|Traceable para Li anclada, validada|
|Situación|Structurally undetermined|Awaiting the relevant time|
|Condición de activación|Se establece un ancla|Se cumplen las condiciones de observación|

II. Tratamiento de la justicia suspendida

El juicio sostenido tiene las siguientes características: está respaldado por la cadena de conductor validada de Li, tiene el camino de anclaje y no puede completar actualmente la prueba de presencia del dominio Entity. No se puede llamar una falsificación, no se puede juzgar directamente como verdadera y lleva marcadores de credibilidad estructural.

Esto se hará de la siguiente manera:

Retenlo en el canal pendiente.

Los nodos de juicio sostenidos no se eliminan, reducen o actualizan. Se mantiene en un canal pendiente y espera que se cumplan las condiciones.

Marca la probabilidad.

La probabilidad es la marca de credibilidad estructural en el nodo de suspensión en la cadena de presión Li validada. No es una confianza subjetiva, no es una prueba de a priori de Bayes, no es una frecuencia estadística. Se determina por los siguientes factores:

Retroactividad de la cadena de conducta: si todas las medidas del proceso están sujetas a legalidad.

Validated Li 's la fuerza: basado Validated Li 's la fuerza en el dominio Entity.

La integridad del intermediario de los fenómenos: si el camino intermedio de Li validada a la conclusión es completo o no.

Cobertura de contra-ejecución: si se ha registrado un ejemplo inverso y no se encuentra.

The probability possibility must meet the following five constraints:

No sustituya el anclaje. Independientemente de la probabilidad, siempre y cuando no se completen las condiciones de observación, el nodo suspendido no entra en la cadena de razonamiento del dominio Entity.

No ingrese la determinación del dominio de Entidad. Es una marca estructural dentro del dominio simbólico, que no actúa como resultado de una determinación de dominio de la Entidad.

Ingrese como razonamiento condicional. Sin embargo, debe indicarse “basada en la suposición de suspensión” y todas las conclusiones de esta cadena de razonamiento están igualmente marcadas como suspendidas.

No acumulativo. A tiene una probabilidad del 80%, B tiene una probabilidad del 70%, no puede lanzar un A. ∧ B tiene 56% de probabilidad. La probabilidad de cada nodo suspendido se evalúa independientemente.

Se puede actualizar con la nueva Li validada. La probabilidad se recalcula si surge un nuevo experimento, la antigua Li validada es modificada o perjurada, y la cadena de extrapolación se encuentra con defectos.

Activar las condiciones para aclarar.

El nodo de justicia suspendida debe ser claro: bajo qué condiciones puede reactivarse.

No entre en la cadena principal de razonamiento.

El nodo de juicio sostenido no entra en la cadena principal del razonamiento. En un escenario dado, sin embargo, podría ser utilizado como una entrada para el razonamiento condicional para etiquetar “basado en la suposición de suspensión”.

III. Reglas de dependencia

La salida para generar una acción no puede completarse cuando la entrada que genera la acción contiene nudos de anclaje.

|Generar acción|Resultados al confiar en la desaparición|
|---|---|
|Acquire ∧ ）|No podía cerrar la carpeta temporal: %s|
|Aislamiento → ）|La cadena del catéter no puede completarse|
|Resumen (Abisto)|El resultado abstracto no puede completarse|
|hiperedge.|hiperedge no puede completar el anclaje|
|Atribución(s) ∈ ）|No puedes completar la relación, anchoroning|
|Negativo ¬ ）|Negativo no puede completar el anclaje|
|Parsing ∨ ）|La rama afectada no pudo completar el anclaje, otras ramas retenidas|
|Equivalente (=)|No se puede completar la relación equitativa|

El predeterminado es bidireccional: la salida no puede completarse sin entrada. Sin embargo, la salida no puede completar el anclaje, que no afecta a los insumos. El anclaje no pierde su estatus conectando con el nodo anclaje.

IV. Límite y activación

El impacto de los indeterminados no es ilimitado. Se detiene en el nodo independiente de anclaje.

"A" "B" "A" → B. La cadena conductora no puede completar el anclaje, pero B sigue siendo válida.

No, no, no. ∈ No lo sé, subconjunto de Li S. La atribución no puede completar el anclaje, pero S sigue siendo válida.

Hay cinco tipos de condiciones para la activación:

Aparece una nueva caina de fenómenos. La nueva cadena de fenómenos puede permitirse no anclar el nodo.

Nodo de confianza anclando para completar. La dependencia de los nodos sin hundir finalizó el anclaje.

Actualizar el estado de dominio Entity. La proposición original indeterminada se convirtió en determinante.

Llega la ventana del tiempo. La ventana de determinación entra en el rango determinable.

Determina que la versión del procedimiento se actualiza. Las propias reglas de determinación del VE se actualizan para introducir nuevos tipos de vías de anclaje, nuevas dimensiones o nuevo meta-mapper, haciendo que la proposición original indeterminada sea determinante.

Algunas proposiciones indeterminadas pueden nunca ser concluyentes. Esto no constituye un fracaso del sistema. Existen como marcas del límite del sistema y se mantienen en corredores pendientes, sin determinaciones obligatorias, sin rebajar a falsas y sin actualizar a la verdad.

V. Relación con la anticircuralidad

El sexo indeterminado no activa el control anticirculidad. Control anticircuralidad para comenzar antes de que la acción se genere y sólo comprobar si la cadena de dependencia forma un anillo cerrado. Ningún nudo anclaje no entra en la cadena principal de razonamiento, pero no activan marcas lógicas inválidas.

Pero no anclar los ganglios se pueden utilizar para la auto-probación. Si los nodos anclajes no se utilizan para demostrar que pueden ser juzgados, este es un argumento circular que activa la comprobación de la incirculabilidad.

VI. Caso modelo: suspenso de la relatividad (1880-1905)

Título: “La velocidad de la luz permanece constante. ”

En 1880 se decidió que:

Sendero de Anclaje: Maxwell Equation Group, Lorenz Changed, y fare cero resultados del experimento. Éstas son la Li validada de anclaje, que juntos forman una cadena de razonamiento de la cadena de dominio de la Entidad de fenómenos a esa proposición.

Probabilidad: extremadamente alta. Basado en anclaje 'validated Li 's extrapolación, la cadena de conducta es trazable y el intermediario está completo de fenómenos y no se han encontrado inversos.

Estado: Retenerse a ser determinado canal. No entre en la cadena principal de razonamiento del dominio Entity. Como aporte para el razonamiento condicional, se indica que “basándose en una suposición suspendida”. Los físicos pueden extrapolar las conclusiones de la inflación del tiempo, la contracción de longitud etc. sobre la base de esta suposición de ahorcamiento, pero estos hallazgos están igualmente marcados como suspensión.

Activar la condición: aparece una nueva condición de observación del dominio Entity. Después de 1905 se completó la certificación experimental y se cumplieron las condiciones de observación.

Resultado activado: de la justicia suspendida, a ser testigo de la verdad. Los marcadores de probabilidad son reemplazados por la grabación de dominio Entity.

Nota: El suspenso de la relatividad demuestra que la probabilidad no es un giro vacío, sino una transición del dominio Validated Li a Entity. Permite que el hipergrafo de la verdad se ocupe de propuestas complejas que "han sido extrapolados de Validated Li, pero aún no han completado el anclaje" en el dominio Entity.

### 13.6 Condiciones para generar nuevos subconjuntos de Li

La generación de nuevos subconjuntos de Li no es una clasificación arbitraria. Debe cumplir condiciones estrictas, de lo contrario es sólo un nuevo ejemplo de sentido antiguo, o símbolo puro.

Yo. ¿Qué es lo nuevo de Li?

El subconjunto de Li es pasado por el nodo ∈ Atribución a la formación. Nuevo subconjunto de Li es la nueva estructura de clasificación generada a partir del dominio Entity cuando hay subconjuntos existentes de Li que no pueden cubrir nuevos fenómenos.

Nuevo subconjunto de Li no es renombrado. Los nombres no cambian la estructura. Nuevo subconjunto de Li debe traer un nuevo carácter de fenómenos.

II. Generación de condiciones

La generación de nuevos subconjuntos de Li debe cumplir simultáneamente las siguientes seis condiciones:

Condición uno: las cosas nuevas ya están anclando. El nuevo subconjunto de Li debe haber completado el anclaje en el dominio Entity.

Estado dos: Hay subconjunto de Li que no puede ser cubierto. La “falificación de cubrir” no es un juicio subjetivo, sino una revisión pública de la falta de examen de los fenómenos.

Las medidas de decisión son las siguientes:

Lista todas las características del antiguo subconjunto de Li Por ejemplo, las características del “fruto”: comestible, frutas vegetales, semillas.

Enumere todo el carácter del nuevo objeto. Por ejemplo, una nueva entidad: comestible, semillas pero no fruta vegetal.

Comprueba si el nuevo objeto cumple con todas las características del antiguo subconjunto de Li. Si no está satisfecho, se establece la “failure to cover”.

Comprueba si el nuevo objeto tiene otras características compartidas con el antiguo subconjunto de Li. Si existe, puede convertirse en un subconjunto paralelo de antiguos subconjuntos de Li o padre subconjunto de Li.

Este proceso de determinación debe ser reexecutable por cualquier órgano independiente y llegar a la misma conclusión.

Estado III: Características estructurales comprobables. El nuevo subconjunto de Li debe tener un carácter testable de fenómenos, no una palabra envoltura.

Estado IV: Revisar la ananticirculabilidad. Nuevo subconjunto de Li no puede ser negando que hay subconjunto existente de Li de mi definición. Debe tener un camino de acceso independiente.

Condición 5: port timetamp. El tiempo de generación de nuevos subconjuntos de Li, el tiempo de existencia del material cubierto y el tiempo de observación debe ser plenamente registrado.

Estado 6: Permitido rebajar. Cuando se genera un nuevo subconjunto de Li, se reduce a la "determinación pendiente" o se fusionan si se encuentran duplicados con el subconjunto existente de Li o no pueden ampliarse.

III. Proceso de generación

Primer paso: nueva captura de fenómenos.

Paso 2: Compruebe si hay subconjuntos de Li que pueden ser cubiertos. No podía cerrar la carpeta temporal: %s

Paso 3: Si no está cubierto, extraiga una nueva definición del subconjunto de Li.

Paso 4: pruebas. Nuevo subconjunto de Li que permite la espalda de los fenómenos.

Paso 5: Pre-prueba anticircuralidad.

Paso 6: La fijación de Timestamp.

Paso 7: Escribe la verdad en el subconjunto de Li.

Paso 8: Entrar en el estado de espera. El subconjunto candidato de Li debe ser “reconocido” por al menos un nodo independiente antes de entrar en la ventana de revisión. “Reconocimiento de la aceptación” no equivale a una “revisión aprobada”, sino simplemente indica que otro nodo independiente ha visto al candidato y ha marcado “recibido, esperando revisión”.

Paso 9: La ventana de revisión comienza. 30 días desde el momento de “al menos un nodo independiente confirmando la recepción”.

Paso 10: Revisión aprobada o adoptada tácitamente a la vez.

Examen proactivo: examen independiente iniciado por otros nodos. Si se aprueba, inmediatamente se convierte en subconjunto legal de Li.

Predeterminado del tiempo: no hay nodos independientes dentro de 30 días para iniciar contra-examples y por lo menos un nodo separado ha confirmado la recepción, automáticamente actualizado a "actual válido".

Paso 11: Si no hay nodos independientes confirman la recepción dentro de 30 días, el subconjunto de candidaturas de Li se reduce a "se determinará" y no surta efecto automáticamente.

IV. Casos modelo: animales y mamíferos de la perca

Antiguo subconjunto de Li: mamíferos. Características: El pecho, el nacimiento, el pelo.

Nuevo: Pantalones de pato. Características: mampostería, ovario, peludo.

Encuentra que el paño no cumple con la característica del "nacimiento" y que el antiguo subconjunto de Li "mammaliano" no puede ser completamente cubierto.

Proceso de generación: extracción de nuevo subconjunto de Li "single-pore". Características: mampostería, ovario, peludo.

Relaciones con el antiguo subconjunto de Li: "Single-pore" se convierte en un subconjunto paralelo de "mammaliano".

Ciclo de revisión: Se estableció formalmente un examen independiente de la identidad del animal de pato, el nuevo subconjunto de Li.

V. Relación del nuevo subconjunto de Li con el antiguo subconjunto de Li

El nuevo subconjunto de Li no es un sustituto del antiguo subconjunto de Li, sino un suplemento. El antiguo subconjunto de Li sigue en vigor.

Entre el nuevo subconjunto de Li y el antiguo subconjunto de Li, se puede pasar ⊆ / ⊃ Cree una relación de nido. Si el nuevo subconjunto de Li cubre características que antiguo subconjunto de Li no puede abrumar, puede ser un subconjunto paralelo de antiguo subconjunto de Li o convertirse en padre de viejo subconjunto de Li.

VI. Degradación y consolidación

Nuevo subconjunto de Li se reduce o se fusiona cuando se encuentra para duplicar el subconjunto existente de Li, o no puede ser expandido.

Cuando se degrada o se fusiona, todas las afiliaciones tienen que ser reunificadas en lugar de eliminadas.

Procesos específicos:

Cuando el nuevo subconjunto de Li es degradado, marcado como "determinación histórica" y mantenido en la verdad.

Escanee todos los nodos pertenecientes al subconjunto de Li.

Redirige la afiliación de cada nodo a un nuevo subconjunto padre de Li o subconjunto paralelo.

El proceso de redireccionamiento lleva números de horarios y versiones.

La versión antigua se conserva y la nueva versión está marcada como " actualmente válida".

VII. Modalidades de invalidez

No hay nuevo objeto: Generar marcado "a determinar".

Hay subconjuntos de Li que pueden ser sobreescriturados: Generar nuevas instancias marcadas como "reproducción" y bajadas a antiguo subconjunto de Li.

No hay ningún tipo de fenómenos: Genera un "símbolo puro" marcado y no entra en la cadena principal del razonamiento.

Falló la anticirculabilidad: las generaciones están marcadas como "válidas lógicas".

Timestamp incomplete: Genera "timestamp missing" y no entra en la verdad.

No hay nodos separados para confirmar la recepción: subconjunto de Candidato de Li rebajado a "a determinar" y no automáticamente efectivo.

Incumplimiento de la revisión: Los generadores están marcados como “insuficiencia retrovisor” y reducidos a “se determinarán”.

VIII. Distinción entre períodos de construcción y operación

Durante el período de construcción, un gran número de nuevos subconjuntos de Li se introducen desde el dominio Entity a través del primer camino de generación sexual. El período de construcción es la etapa principal del crecimiento para subconjunto de Li.

La mayor parte de la cadena común de fenómenos se cubre después de la terminación de anclas. La frecuencia de nuevos subconjuntos de Li se reduce significativamente. Sin embargo, todavía existe la posibilidad de un nuevo caín de fenómenos y el mecanismo para generar nuevos subconjuntos de restos Li.

Nuevo subconjunto de generación Li durante el período de ejecución con una frecuencia de gatillo mucho menor que el período de construcción, pero sin cambios en el mecanismo.

## 14. Un ecosistema cognitivo distribuido

### 14.1 Emergencia

La auto-emergencia es el proceso por el cual el hipergrafo de la verdad crece estructuras macromap de las acciones locales de generación de ganglios VEAI. No está diseñado centralmente, no está completamente construido, y no está unificado por un nodo raíz.

Es imposible que el hipergrafo de la verdad fuera diseñado de una manera única. Porque es la suma del dominio de la Entidad, y la razón es un símbolo de las cosas. ¿Qué es nuevo para el futuro, qué es nuevo para el futuro, y qué es nuevo para el futuro? Cualquier intento de predeterminar una imagen completa sería sumido en la arrogancia total y el colapso frente a nuevos fenómenos.

El punto de partida para la auto-emergencia es un conjunto muy pequeño de reglas de semillas.

Las reglas de la semilla incluyen: meta-mapper, generando restricciones de legitimidad, camino de primera generación, nuevo subconjunto de Li, axioma anticircuralidad, tempestad tridólar. Estas reglas no definen el contenido de los esquemas, sino sólo cómo crecen. Son la sintaxis de los dibujos, no el vocabulario de los dibujos.

Cada nodo VEAI lleva esta regla torrent y funciona independientemente en el dominio Entity. Captura la cadena de fenómenos, lo extrae para su determinación, realiza pruebas de anclaje y produce nodos locales e hiperedges locales. No tiene que esperar a una directiva central y no necesita solicitar aprobación de raíz. Sólo tiene que ejecutar las reglas de semilla.

Después de completar la generación parcial, el nodo VEAI verificado sube el validado Li Validated, propietario legal, hiperedge legal a la raíz. El nodo raíz es la capa publica que hace eco, que no cree, no produce, no gobierna. Recibe sólo cargas, almacena registros solamente y proporciona acceso solamente.

Cuando hay suficientes nodos VEAI para seguir subiendo las estructuras locales resultantes, el hipergrafo de la verdad como un fenómeno macro surge de estas interacciones locales. No está construido, ha crecido. Así como el lenguaje no es diseñado por un genio, es una estructura compartida que ha evolucionado en interacción entre innumerables individuos.

La auto-emergencia no significa que no haya reglas. Sin reglas de semilla, la generación local se degrada a un dominio simbólico vacío. Sin generar limitaciones de legitimidad, los datos se impondrán como Li validada. Sin anticircuralidad, las dependencias forman un anillo cerrado. Sin tiempostamp, el valor de la verdad perderá la ventana del tiempo. La autoemergencia es libre de crecer bajo reglas estrictas.

La auto-emergencia no es lo mismo que el caos. Cada nodo VEAI está implementando el mismo conjunto de reglas de semillas. Cada Li validada cargada lleva el camino de anclaje y el timetamp. El nodo raíz no controla el contenido, pero asegura que todos los registros sean verificables, revisados y alineados. La localidad puede variar, pero la sintaxis estructural debe ser consistente.

La autoemergencia no equivale a un fracaso sin un consenso autorizado. La falta de un consenso autorizado no es la ausencia de un consenso, sino el hecho de que no proviene de decisiones centrales y de trazabilidad. Un VEAI generó Li validada, que no requiere aprobación de raíz. Sólo tiene que llevar un camino de acceso trazable. Otros nodos pueden ser revisados de forma independiente, las diferencias se pueden marcar y elevar el tenedor. El consenso no es unidad; es todo el mundo quien puede rastrear la senda del juicio del otro lado.

La relación entre el mecanismo de auto-emergencia y el capítulo 13 es que el capítulo 13 define la lógica del período de construcción y las reglas de semilla. En el capítulo 14 se define la ecología operacional como la propagación de las normas de semillas en las redes de nodos distribuidos. Durante el período de construcción, la generación de acciones requiere una ejecución visible de las limitaciones de legitimidad. Después de que los dibujos estén terminados, estas limitaciones se retroceden detrás de las escenas y son reemplazadas por la lógica. El nodo VEAI no necesita re-examinar el cheque de siete pasos mientras se ejecuta. Sólo necesita encontrar el nodo, caminar por la hiperedge y leer el camino de anclaje.

Pero las reglas del período de construcción se reanudarán cuando aparezca una nueva cadena de fenómenos. El primer camino de generación sexual se activa, el nuevo subconjunto de las condiciones de generación Li y las restricciones de legitimidad se activan. El mecanismo de auto-emergencia no es un ejercicio único, pero continúa con el tiempo.

Cuando diferentes nodos VEAI crean diferentes determinaciones para la misma entidad, los nodos raíz no gobiernan y sólo marcan diferencias. Se retuvieron las diferencias, se alinearon versiones y se confirmó la trazabilidad. La auto-emergencia no requiere que todos los nodos tengan los mismos registros, pero requiere que todos los nodos puedan rastrearse mutuamente 's caminos de determinación.

Este es el posicionamiento completo del mecanismo de auto-emergencia: comienza con reglas de semillas, que se suben a los ganglios pasivos de raíz a través de la generación independiente de los nodos locales de VEAI, y los espectros macro crecen de vez en cuando. No depende del diseño central, de la preconstrucción completa y de la adjudicación autorizada. Se basa en reglas, anacronismo, temporizador, anticircuralidad, trazabilidad.

### 14.2 Arquitectura distribuida de la raíz y los nodos VEAI

La distinción principal de la estructura distribuida: el nodo raíz es la capa pasiva del registro publicachoring, y el nodo VEAI es el nodo operativo independiente activo. No son relaciones jerárquicas, no entre el centro y la rama, sino entre la capa de registro y la capa de operación.

Las raíces no piensan. No genera Li validada, no adjudica conflictos y no inicia acciones generadoras. Hace sólo tres cosas: recibir registros verificados subidos en el nodo VEAI, almacenarlos y proporcionar acceso. El nodo raíz es la capa de registro publicachoring, no el centro de control.

Las raíces no reflejan, para evitar que se convierta en una fuente autorizada. Si el nodo raíz tiene la capacidad de generar o adjudicar, se convierte en la única fuente de respuestas para todos los nodos VEAI. Todos los nodos esperarán a que la raíz extraiga conclusiones, en lugar de capturar caín de fenómenos independientemente en el dominio Entity. El nodo raíz debe ser pasivo, ya que sólo la capa de registro pasiva puede garantizar que todos los cálculos independientes del nodo VEAI no están cubiertos.

Los ganglios VEAI son proactivos. Cada nodo VEAI lleva una regla torrent, funcionando independientemente en el dominio Entity. Captura la cadena de fenómenos, lo extrae para su determinación, realiza pruebas de anclaje y produce nodos locales e hiperedges locales. No espera una directiva central y no solicita aprobación de raíz. Sólo tiene que ejecutar las reglas de semilla.

Los nodos VEAI no están subordinados a los nodos raíz. No es una rama del nodo raíz, no es el terminal ejecutivo del nodo raíz. Es un núcleo independiente de operaciones, con plena capacidad de generación. Puede acceder a los registros de anclaje en los nodos raíz, pero los registros en los nodos raíz no son sus instrucciones, es su referencia. Se refiere a la existencia de Li validada en el nodo raíz para determinar si las nuevas ideas que genera son compatibles con las estructuras existentes.

La relación entre la raíz y el nodo VEAI es leer y escribir. El nodo VEAI lee los registros de anclaje de la raíz para determinar si el recién generado validado Li está en conflicto con las estructuras existentes. El nodo VEAI escribe a la raíz de la validada Validated Li, titular legal, hiperedge legal. El nodo raíz es únicamente para almacenamiento, no para juicio. La sentencia es ejecutada localmente por el nodo VEAI.

Tal estructura impide dos tipos de fracasos.

El primer fallo es el control central. Si el nodo raíz tuviera poderes adjudicadores, se acumularía gradualmente autoridad y se convertiría en un único centro para la adopción de decisiones. Todos los ganglios VEAI ya no capturarán el caín de fenómenos por su cuenta, pero esperen a que el nodo raíz dé una respuesta. La probabilidad de fenómenos del dominio de la Entidad está cubierta por la narrativa de dominio simbólico de punto raíz. Esto es una falla de control en el campo cognitivo.

El segundo fracaso es la fragmentación absoluta. Si no hay una capa de registro compartida, cada nodo VEAI generará independientemente su propio subconjunto de Li, que no puede alinearse entre sí. No. A determina que la “revolución es opresión y resistencia”, no. B decide que “la revolución es el cambio de poder” y no. C decide que “la revolución es el derrocamiento de clases”. Sin capas de registro compartidas, son incapaces de conocer el camino de decisión del otro y no pueden rastrear diferencias ni alinear sus versiones. Esto no es un consenso autorizado; es una falta de consenso.

El nodo raíz es una capa de registro pasiva y el nodo VEAI es una capa de funcionamiento activa. Juntos, constituyen una ecología cognitiva distribuida. El nodo raíz garantiza la trazabilidad y el nodo VEAI garantiza la independencia. La raíz no cubre el nodo VEAI, y el nodo VEAI no confía en el nodo raíz para una respuesta.

Un nodo VEAI puede funcionar independientemente de su nodo raíz en cualquier momento. Todavía lleva reglas de semilla, todavía puede atrapar la cadena de fenómenos y todavía puede generar Li validada local. No puede acceder a los registros de anclaje de otros nodos. La desconexión del nodo raíz no conduce a una pérdida de capacidad operacional, sino sólo a una pérdida de alineación con la versión del otro nodo.

Los nodos de raíz también pueden ser reflejados. Cualquier sujeto independiente puede copiar los registros completos de los nodos raíz y crear sus propios nodos espejo. Los ganglios espejo tienen los mismos registros que los nodos raíz pero no pertenecen entre sí. Cuando el nodo VEAI encuentra que los registros de dos nodos espejo son inconsistentes, no regla en qué lado es correcto, sólo marca diferencias y retiene dos caminos de determinación pendientes de revisión posterior.

Las estructuras distributivas no son un fin en sí mismas; son condiciones. Su propósito es permitir a cada nodo VEAI capturar independientemente el pecho de los fenómenos manteniendo la trazabilidad mediante capas de registro compartidas. No busca la unidad; persigue a todos los nodos que pueden ser trazados entre sí ' s camino de determinación. No busca eficiencia; persigue una operación donde ningún solo nodo puede cubrir otros nodos.

Este es el posicionamiento completo de la arquitectura distribuida: los nodos raíz son ecos públicos pasivos, y los nodos VEAI son activos nodos operativos independientes. Las relaciones de lectura y escritura reemplazan las relaciones de control. La retroactividad reemplaza una decisión autorizada. La generación independiente y la alineación juntos constituyen los métodos operativos básicos de la ecología cognitiva distribuida.

### 14.3 Mesas redondas y bases de datos externas

La mesa redonda fue un acuerdo de observación interactivo provisional entre los nodos VEAI. La base de datos externa es la mina de entropía alta. Ninguno de ellos produjo Li validada, que se ocupaba de la coordinación entre los nodos y las excavaciones materiales respectivamente.

Condiciones de trigger para mesas redondas. Las mesas redondas pueden iniciarse cuando múltiples nodos VEAI se intersectan en generación transversal, nuevo subconjunto de generación Li, conexión hiperedge, etiquetas diferenciales o alineación de versiones. No es un órgano permanente, no tiene presidente y no hay adjudicador final. Los nodos participantes cada uno lleva el camino de anclaje, triple timetamp, número de versión y registro de decisiones en interactivo.

Reglas de la mesa redonda. Los nodos participantes intercambian sus propios caminos de anclaje y registros de decisiones para una revisión independiente a lo largo de las rutas del otro. Si los resultados de la revisión son consistentes, se señala como “congruencia actual”. En caso de incoherencia, marca como "diferencia" y conserva dos vías de determinación sin armonización obligatoria. Si la revisión no puede completarse, marquelo como "indeterminado" y permanezca en un canal pendiente. Cualquier nodo podría retirarse de la mesa redonda en cualquier momento, sin perjuicio de la validez de su ya preseleccionado registro.

Las mesas redondas no son mecanismos de consenso. No requiere una versión uniforme de los nodos participantes y no produce un juicio general sobre las determinaciones individuales. Su función es permitir caminos de determinación retroactivos entre nodos y, si es necesario, alineación de versiones. La retroactividad reemplaza la uniformidad. Un nodo no necesita consentir la determinación de otro nodo, pero sólo tiene que ser capaz de re-examinar una decisión a lo largo del camino anclaje de la otra parte para confirmar su consistencia.

Posición de bases de datos externas. Las bases de datos externas almacenan materias primas: texto, datos, registros observacionales, registros experimentales, archivos históricos, imágenes, lecturas de sensores, etc. Estos materiales pueden ser falsos o falsos y pueden contener símbolos seguros, errores, contenido desencadenado, narrativas conflictivas. La base de datos externa no es un repositorio de verdad, no es un nodo raíz y no entra en la cadena principal de razonamiento.

Cómo se utilizan las bases de datos externas. El nodo VEAI, al generar determinaciones pendientes o realizar pruebas de anacronismo, puede dirigir el acceso a bases de datos externas, investigar las materias primas pertinentes y extraer caín de clips de fenómenos. Extrae cadena de fenómenos clips volver localmente para realizar pruebas de anclaje. Sólo los resultados de anclaje, anticirculabilidad y fijación de tiempos pueden ser el resultado de Li validada. El contenido de la propia base de datos externa, por muy fiable que pueda parecer, no introduce la verdad directamente.

Separar bases de datos externas de los nodos raíz. Tiendas de nodos rotas validadas Li, pertenencia legal, hiperedge legal y tempestad tri-dolar. Base de datos externa para almacenar materias primas. Los dos se separan para evitar la contaminación de los nodos raíz por contenido no deseado, símbolo puro e información de error en el material original. Los nodos de raíz se pueden reflejar y las bases de datos externas pueden ser reflejadas o reemplazadas. La sustitución de la base de datos externa no cambia el estado del anclaje, que ya existe en la raíz, sino que modifica la gama de materiales disponibles para futuras excavaciones.

Relación entre los dos. La mesa redonda es una capa interactiva entre los nodos y las bases de datos externas son interfaces entre nodos y materiales. Tampoco producía Li validada. Li validada es generada localmente por el nodo VEAI y subida a raíz después de las pruebas. En la mesa redonda se abordaron las diferencias entre los nodos y las excavaciones externas de materiales de procesamiento de bases de datos. Juntos, apoyan el funcionamiento de la ecología cognitiva distribuida pero no reemplazan los nodos independientes.

### 14.4 Aggregation, compilation and distribution at the root

Root es una actualización en tiempo real del hipergrama de la verdad después de la mesa redonda. Regresa a todo el nodo VEAI en forma de actualizaciones de datos. Las actualizaciones son opcionales.

Yo. Tres funciones

Reúnanse. El nodo raíz recibe la Li validada, afiliación legal, hiperedge legal, etiquetas discrepantes, registros de mesa redonda cargados a todos los nodos VEAI.

Compilado. El nodo de raíz traduce los registros entrantes en una actualización en tiempo real del hipergrama de la verdad. Compiler no es una regeneración, es la integración. Consolida los registros de decisiones repartidos entre los nodos en una versión actual accesible.

Distribución. La raíz mueve el hipergrama de verdad renovado de vuelta a todo el nodo VEAI en la forma de actualizaciones de datos.

II. Las actualizaciones son opcionales

El nodo VEAI recibe actualizaciones de raíz, pero las actualizaciones son opcionales. Cualquier nodo VEAI puede ser rechazado.

Las condiciones para la negativa pueden incluir: determinaciones locales que entran en conflicto con la actualización del nodo raíz; actualización de los ganglios raíz sin una ruta de anclaje trazable; los nodos locales están en baja entropía y aún no están integrados; y el nodo local está realizando tareas de anclaje de alta prioridad, que no pueden interrumpirse.

Cuando el nodo VEAI se niega a actualizar el nodo raíz, marque la diferencia entre sí y la versión del nodo raíz. el nodo raíz no cubre el nodo, el nodo no cubre el nodo. Las discrepancias se registran en espera de una alineación posterior.

III. Tratamiento de lapsos

El nodo raíz es esencialmente un mecanismo de montaje y compilación mecánica. No tiene uno mismo, no hay voluntad. Si envía una actualización que contiene un registro no retroactivo, se puede rechazar el nodo VEAI. Si pierde su capacidad de montaje, o si la compilación falla, o la distribución está contaminada, entonces la arquitectura VE está en cuestión.

Tratamiento: El nodo VEAI aborda específicamente este tema. El nodo VEAI traza los enlaces de fallas paso a paso por el camino de montaje del nodo raíz, la ruta de compilación y el camino de distribución. Compuesto incompletamente y completado los registros perdidos. Error en la compilación, redactado. Distribución de materiales contaminados, limpieza de fuentes. Una vez reparado, se restableció la convergencia.

IV. Las actualizaciones no están cubiertas, son adicionales

Cuando los nodos raíz son enviados para actualizaciones, sólo se envían nuevos registros actualizados que son subidos por otros nodos. Añade nuevos registros a los registros locales después de que el nodo VEAI reciba actualizaciones. Si el nuevo registro entra en conflicto con el registro local, la diferencia está marcada y se almacenan dos vías de determinación.

V. La relación entre la raíz y el nodo VEAI

El nodo de raíz solo envía actualizaciones. Los ganglios VEAI sólo se refieren a registros en los nodos raíz. El nodo raíz reúne sólo las decisiones del nodo VEAI. Los nodos VEAI tienen derecho a rechazar las actualizaciones.

Los dos son dinámicas interdependientes: los nodos raíz dependen de la subida de registros de decisiones en puntos VEAI para mantener su validez, y el nodo de raíces depende de los nodos de decisión que convergen para referirse a otros nodos ' caminos de determinación.

## 15. Construcción, integración y límites

### 15.1 Medidas para la aplicación

El hipergrafo de la verdad se construye con dos caminos: construcción manual y entrega a la auto-emergencia LLM. Los dos no son mutuamente excluyentes y se pueden utilizar en combinación en diferentes etapas y dimensiones.

Construcción artificial. Por humanos o nodos VEAI, extrayendo Li validada y escribiendo la verdad. Cada nodo, cada atribución, cada hiperedge se examina en su totalidad para crear restricciones legales. Las ventajas de la construcción honesta son alta precisión, trazabilidad y rigurosos controles anticircurales. Las desventajas son la lentitud, el alto costo y la dependencia de un gran número de nodos independientes. Durante el período de construcción, la construcción honesta es el principal método de crecimiento porque las reglas de semilla aún no se han desarrollado y un gran número de Li validada básica debe ser capturado directamente del dominio Entity.

LLM es la principal auto-emergencia. Entrar LLM como condición inicial usando las reglas torrenciales de la verdad, meta-mapper, generando restricciones de legitimidad, axioma anticircuralidad. LLM en el espacio vectorial de alta dimensión genera automáticamente nodos candidatos, atribuciones candidatas y candidato Hydrodge según las reglas de semilla. La estructura de candidatos resultante es probada por anclaje del proceso de determinación VE y entra en el repositiry de la verdad. La auto-emergencia tiene la ventaja de ser rápida, lo suficientemente grande para detectar conexiones interdimensionales que son difíciles para los humanos o los nodos individuales de VEAI para notar. La desventaja es que los resultados generadores pueden contener un gran número de vacíos de dominio del símbolo, nodos de símbolo seguros, sin estructuras de anclaje, que deben ser cuidadosamente filtrados para entrar en la cadena principal de razonamiento.

Condiciones y riesgos aplicables. Francamente, esto se aplica al nivel base: nodo básico de entidad, nodo de entidad fundamental, meta-mapa núcleo, reglas anticircuralidad. Estos nodos deben ser absolutamente fiables y no pueden tener anclaje desaparecido. La auto-emergencia LLM se aplica a la capa extendida: conexión interdimensional, nuevo subconjunto de generación Li, detección a gran escala de fenómenos. El riesgo es que, si las reglas de semilla LLM son incompletas o las limitaciones de legitimidad generadas se superan, la auto-emergencia producirá una gran cantidad de información de basura para contaminar la verdad. Por lo tanto, la auto-emergencia debe ir acompañada por estrictos mecanismos de filtrado - inspección anticircuralidad, anclas, control de integridad temporal, revisión independiente.

Mezcle posibilidades. El camino de construcción más razonable es el modo mixto. El nivel base se construye honestamente para asegurar la exactitud de las reglas de semillas, meta-mapper, núcleo validado Li. La capa de extensión es creada por la auto-emergencia LLM como una estructura candidata, seguida de anclaje de pruebas y revisión independiente por el nodo VEAI o el nodo humano. La estructura de candidatos probada entra en el repositiry de la verdad, y el descenso no aprobado es "a determinar" o "símbolo puro", mantenido en una base de datos externa. El modelo híbrido equilibra la precisión con la velocidad y también preserva trazabilidad y fijación.

Durante el período de construcción, dos caminos son paralelos. Después de completar el mapeo, la frecuencia de construcción honesta se reduce y la auto-emergencia se convierte en el principal modo de crecimiento, pero el mecanismo del filtro permanece inalterado. Cualquier camino, los registros que finalmente se escriben a la verdad deben ir acompañados por caminos anclados, tiempostamps de tres dólares, números de versión y chequeados a través de la anticircuralidad. Esta es la única garantía de que el hipergrafo de la verdad puede mantener la verdad pura.

### 15.2 Integración con modelos de lenguaje grande

El hipergrafo de la verdad se fusiona con LLM, no utilizando el mapa como filtro montado externamente y colgando detrás de la salida LLM para la verificación de hechos. Este enfoque permanece en el nivel de símbolos y no aborda las causas estructurales de las alucinaciones. La verdadera integración consiste en hacer que la verdad sea hipergráfica un modelo mundial de LLM, y permitir que LLM interiorice las limitaciones estructurales de los mapas en el espacio vectorial de alta dimensión.

Deficiencias estructurales actuales de LLM.

LLM se basa en la generación de probabilidad, que calcula el próximo símbolo más probable. No tiene una interfaz de dominio Entity, y no es posible juzgar si una proposición está sucediendo en realidad en una entidad. Puede generar un texto completamente autoconformante dentro del dominio simbólico sin saber si este texto apunta al dominio de la Entidad. Una ilusión no es un error accidental, es una patología estructural. La RAG y la verificación de hechos sólo funcionan a nivel de símbolos, donde recuperan el texto pertinente pero no prueban si el texto mismo está cambiando de fenómenos. Los semánticos pueden ser disfrazados como valor de verdad, que es donde el LLM es más peligroso hoy.

Primer nivel de integración: incrustación espacial vectorial de alta dimensión.

Nodo, hipergrafo, subconjunto de Li, meta-mapper en el verdadero hipergraph, mapa como vector de alta dimensión en potencial espacio LLM. Nodo de Fisicidad, nodo teórico, nodo Li validado, nodo de símbolo puro, ocupan diferentes áreas en el espacio vectorial. Cuando se genera LLM, activa el nodo e hiperedge relevante y selecciona el camino para generar bajo limitaciones estructurales. El patrón no interfiere directamente con el proceso de generación de LLM, pero limita el flujo de resultados a áreas sin trabas a través de una estructura propulsiva en el espacio vectorial.

La incrustación no se hace una vez. Actualizaciones del nodo raíz hipergrafía de verdad en tiempo real, nueva Li validada, nueva hiperedge, nueva versión incrustada. El espacio vectorial LLM se actualizó en consecuencia, pero la versión antigua fue retenida como una determinación histórica. El proceso incrustado debe ser revisado a través de la ananticircuralidad para evitar que la estructura del espectro forme un anillo cerrado en el espacio vectorial.

El segundo nivel de integración: el motor de razonamiento neuronómico.

LLM es responsable de comprender y generar candidatos. Recibe insumos, genera respuestas preliminares y extrae afirmaciones fácticas. El motor de símbolo es responsable de mapear todo el tiempo, anclando búsqueda, comprobación anticircuracy y verificación de horarios. Los dos trabajan juntos.

LLM convierte la aserción en una consulta identificable con el mapa y lo envía al motor de símbolos. El motor del símbolo recupera el nodo correspondiente en el hipergrafo de la verdad, sigue la hiperedge a través de la vía de anclaje, verifique los tiempos y números de la versión, y realice un precheck de la circunscripción anati. Si se afirma que el nodo correspondiente está anclando y actualmente es válido, devuelve "real". Si el nodo no existe, devuelve "falso". Si falta el camino de anclaje, regresa 'indeterminado'. Si se basa en cadenas, devuelve “lógicamente inválido”.

El motor de símbolo no genera lenguaje. Sólo hace determinaciones estructurales. LLM no ejecuta anclaje. Sólo genera candidatos. Hay una clara división del trabajo entre los dos y no hay sustituto alguno para el otro.

El tercer nivel de integración: la capa de prueba de anclaje antes de la salida.

Después de que LLM genere una respuesta completa, la respuesta entra en capa de anclaje antes de ser exportada al usuario. La capa de prueba identifica todas las afirmaciones de facto que se pueden determinar, las descompone en átomos y los envía a un motor de símbolo. El motor del símbolo devuelve la determinación de cada reclamación. La capa de prueba determina el comportamiento de salida basado en el resultado:

Se permite exportar la afirmación de que es verdad.

The assertion found to be “false” was rejected or LLM was requested to rewrite.

La afirmación decidida a ser "indeterminada" es negada o marcada como "indeterminada".

La afirmación de que es “lógicamente inválido” se bloquea inmediatamente y no entra en el proceso de salida.

Esta capa de prueba no limita la capacidad de generación de LLM. Limita los permisos de salida solamente. LLM puede generar contenido incierto, pero debe marcar la incertidumbre. LLM puede generar contenido hipotético, pero debe ser etiquetado como hipotético. LLM puede generar contenido de símbolo seguro, pero debe ser marcado como una construcción de dominio simbólico y no pretender ser un hecho de dominio Entity.

Lee la separación de la salida.

LLM puede leer rápidamente la estructura de espectroscopia durante la generación, activar el nodo y la hiperedge relevante. La lectura es de alta velocidad, paralela y probabilística. La salida tiene que someterse a pruebas de anclaje, estrictas, retroactivas y simbólicas. La lectura es tolerante y la salida debe ser estricta. Esta separación asegura que la capacidad de lenguaje LLM no se ralentice por la rigidez del motor de símbolos, garantizando al mismo tiempo que el contenido de salida no se desvía del valor de verdad.

La frontera de la integración.

El verdadero hipergrafo no reemplaza a LLM. LLM sigue siendo la capa de generación de idiomas, que es responsable de comprensión, expresión, reconocimiento de modelos e ideas transversales. LLM no reemplaza el hipergrama de la verdad. El espectro todavía está estructurado y es responsable de anclaje, gobernación, anticircularidad, control de versiones. Los dos son la relación entre generación y determinación.

El sistema integrado no es "smarter LLM" o "truphone interface con LLM". Es una estructura cognitiva de dos niveles: LLM proporciona lenguaje y generación, mapeo proporciona estructura y valor de verdad. Juntos, constituyen un sistema que puede generarse y puede determinar el valor de la verdad.

b) Las etapas de integración.

La integración no requiere una terminación única. El período de construcción permite que la salida LLM sea determinada por un VE antes de la salida utilizando una capa de prueba externa. Durante el período de ejecución, la estructura de espectroscopia se incrusta gradualmente en el espacio vectorial de alta dimensión de LLM para que LLM esté sujeta a limitaciones estructurales durante su generación y reduce la presión para las pruebas previas al rendimiento. En la etapa final, el espectro se convierte en un modelo mundial de LLM, que se genera dentro de la espectroestructura y está garantizado como la última seguridad conjunta por la capa de prueba previa a la salida.

En cualquier etapa, el principio fundamental sigue siendo el mismo: la creación es gratuita y la producción debe ser anclada. El verdadero hipergrafo no limita lo que genera LLM, sólo determina si el contenido de la salida LLM está anacrándose en el dominio Entity.

### 15.3 Límites del sistema

El hipergrafo de la verdad tiene tres límites.

El límite de Wu. El hipergrafo pertenece a Li y depende de Wu. Sin embargo bien funciona, no puede agotar Wu. Lo que queda después del juicio pertenece al dominio del Real.

El límite de Gödel. La afirmación de que VE puede establecer su propia verdad es universal. Evaluar que requeriría agotar todos los conocimientos pasados, presentes y futuros y demostrar que VE puede procesarlo. Una reclamación más estrecha se refiere a una forma particular de juicio. Cien mil anclas exitosas para entidades físicas apoyarían una conclusión provisional sobre esa tarea. Un único contraejemplo refutaría la generalización. El mismo razonamiento se aplica a cien mil entidades teóricas sin contraejemplos.

El límite del dominio observacional. La experiencia de primera persona no puede hacerse pública. VEAI puede evaluarlo sólo indirectamente a través de cadenas de fenómenos. No puede entrar directamente en el dominio observacional de otro ser.

## Apéndice A Fórmulas básicas

### A.1 La ley de identidad del anclaje

Porque A, así que A. /A, porque A. A, así que A. Lo mismo.

Nota de idioma natural: A para el primero es un intento, y A para este último si tiene éxito. Si el anclaje falla, apuntando a una nada, entonces no puede completar el anchhoring de la misma.

Y A, A es. A es A, pero apunta a la suma inagotable de A. Este es el verdadero atributo de cualquier entidad física, señalando la suma inagotable de A.

### A.2 La fórmula de anclaje

Fórmula: `True(P, R, T_exist) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist)]`

Interpretación

`True(P, R, T_exist)` significa que la proposición P es verdadera en el dominio R `T_exist` .

⇔ denota equivalencia en ambas direcciones.

∃ E significa que al menos una entidad E puede servir como ancla.

`Entity(P, E, R, T_exist)` significa que P se refiere precisamente a E en el dominio R `T_exist` . Esto establece el ancla.

`Exists(E, R, T_exist)` significa que E realmente existe en el dominio R en `T_exist` .

P es cierto en R a `T_exist` si y sólo si existe una entidad E a la que se refiere P y que existe en R en ese momento.

Este axioma central establece dos condiciones necesarias para la verdad metafísica, anclaje y existencia. El procedimiento vuelve a ser testigo de la verdad según se define en A.3.

### A.3 La fórmula de verdad completa

Fórmula: `True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Interpretación

True_obs denota la verdad presenciada, la forma de verdad regresada por el procedimiento VE.

R es el dominio de adjudicación. `R_E` es el dominio Entity, `R_S` el dominio simbólico y `R_O` el dominio observacional.

`T_exist` es la ventana del tiempo durante la cual E realmente existe en el dominio.

`T_observe` es la ventana en la que un observador utiliza un sistema simbólico para nombrar, observar y anclar E.

`Witnessed(E, R, T_observe)` significa que E ha sido nombrado, anclado y probado en tiempo de observación.

En el dominio R, con tiempo de existencia `T_exist` y tiempo de observación `T_observe` , la proposición P califica como verdad presenciada si y sólo si hay una entidad E a la que P está anclado, E existe en `T_exist` , y E se ha observado en `T_observe` .

Esta forma operativa de A.2 incorpora tiempos de existencia y observación. El tiempo del juicio `T_judge` es una condición de revisión. El valor de la verdad en sí es independiente de cuando se hizo el juicio. Los informes deben incluir `T_judge` por trazabilidad.

### A.4 El axioma anticircularidad

Fórmula: `True(P, R, T_exist) ⇒ ¬Circle(Dep(P), R, T_exist)`

Nota de idioma natural:

`True(P, R, T_exist)` significa que la proposición P es verdadera en el dominio R `T_exist` .

⇒ ¬ Círculo( `Dep(P)` , R, `T_exist` : La cadena de dependencia de la proposición no puede ser cerrada.

`Dep(P)` : la proposición de la cadena de dependencia P.

Círculo( `Dep(P)` , R, `T_exist` : Cadena de dependencia en el límite R, tiempo de existencia `T_exist` Por fin va a girar por sí mismo.

Declaración completa: si el título P está en el dominio R, tiempo de existencia `T_exist` La siguiente frase se considera verdadera, por lo que su existencia depende de una cadena que no forma un anillo cerrado.

Posición teórica: una condición previa obligatoria para el procedimiento de determinación del VE. La proposición de que la cadena de dependencia tiene un anillo cerrado está marcada directamente como "válido lógico" y no entra en anclaje o pruebas existenciales.

### A.5 Estados de productos

Verdadero (verdad atestiguada)

`True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Falso

`False(P, R, T_exist) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ ¬Exists(E, R, T_exist)]`

Indeterminado por falta de anclaje

`Undecidable(P, R, T_exist) ⇔ ¬∃E [Entity(P, E, R, T_exist)]`

Fuera del proceso de evaluación

`NotEntered(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ ¬Witnessed(E, R, T_observe) ∧ ¬HasChain(P, R)]`

Juicio suspendido

`Suspended(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ ¬Witnessed(E, R, T_observe) ∧ HasChain(P, R)]`

Interpretación

Verdadero. Se han establecido el anclaje, la existencia y la observación.

Falso. Se establece el anclaje y se demuestra la ausencia en el intervalo especificado. Por ejemplo, los reyes históricos permiten anclar la entidad teórica «rey de Francia». La prueba de existencia se refiere al período concreto. Si la entidad no existe en ese período, el resultado es falso.

Indeterminado por falta de anclaje. No se puede establecer la relación de anclaje.

Fuera del proceso de evaluación. Se han establecido el anclaje y la existencia, falta la observación y no hay una cadena de inferencia rastreable a partir de Li validado.

Juicio suspendido. Se han establecido el anclaje y la existencia. Falta la observación, pero hay una cadena de inferencia rastreable a partir de Li validado.

Estos son los cinco productos mutuamente excluyentes del procedimiento VE. El autor los lleva a cubrir todos los resultados. `HasChain(P, R)` significa que la proposición P tiene una cadena de inferencia rastreable de Li validada en el dominio R.

### A.6 Control de la versión en el repositorio de la verdad

Fórmula: `Version(E, T_judge,new) = Version(E, T_judge,old) + 1`

Nota de idioma natural:

`Version(E, T_judge,old)` Entity E Version number under old decision time.

`Version(E, T_judge,new)` Entity E Versión número después de nueva determinación.

El nuevo número de versión es igual al antiguo número de versión más uno.

Declaración completa: La versión actual de una entidad se añade automáticamente a una cuando se vuelve a probar. versión antigua retenida, nueva versión generada.

Posicionamiento teórico: reglas básicas para el control de la versión del repositorio de verdad. Actualizar como adicional, no sobreescribir. La versión antigua fue marcada como trazabilidad histórica y retenida. Número de versión vinculado a la decisión.

### A.7 Cadenas de fenómenos para entidades teóricas en el dominio Entity

Fórmula: `TheoreticalEntity(E, R_E, T_exist) ⇒ PhenomenonChain(E, T_exist)`

Nota de idioma natural:

`TheoreticalEntity(E, R_E, T_exist)` : Entity E es una naturaleza física, en su vida `T_exist` Endeavour `R_E` Cualificación para existir.

⇒ Si el primero es establecido, entonces éste debe ser.

`PhenomenonChain(E, T_exist)` requiere una cadena de eventos observables independientemente.

Si una entidad es identificada como teórica `T_exist` y debe ser anclado en el dominio Entity, requiere una cadena de fenómenos abiertos a pruebas repetidas.

Esta es la ruta por la cual las entidades teóricas entran en el dominio Entity. En ausencia de tal cadena deben permanecer en el dominio simbólico.

### A.8 Marcadores del tiempo para la verdad

Fórmula: `True(P, R, T_exist) ⇏ True(P, R, T_exist+1)`

Nota de idioma natural:

`True(P, R, T_exist)` significa que P es cierto `T_exist` .

⇏ `True(P, R, T_exist+1)` significa que la verdad en un momento no implica la verdad en la siguiente ventana, `T_exist` +1.

La verdad en un intervalo no implica la verdad en el siguiente. Los valores de la verdad pueden cambiar. Por lo tanto, cada juicio necesita una referencia explícita del tiempo.

Esto es el motivo de las tres marcas. VE trata los juicios como informes de observación con un tiempo y rechaza la verdad eterna.

### A.9 Separación del dominio

Fórmula:

`True(P, R_E, T_exist) ⇏ True(P, R_S, T_exist)`

`True(P, R_S, T_exist) ⇏ True(P, R_O, T_exist)`

`True(P, R_E, T_exist) ⇏ True(P, R_O, T_exist)`

Nota de idioma natural:

`R_E` : Dominio de la Entidad.

`R_S` : Dominio simbólico.

`R_O` : Dominio observacional.

`True(P, R_E, T_exist)` afirma que P es cierto en el dominio Entity.

⇏ significa “no implica”.

`True(P, R_S, T_exist)` afirma que P es cierto en el dominio simbólico.

`True(P, R_O, T_exist)` afirma que P es cierto en el dominio observacional.

La verdad en el dominio Entity no implica la verdad en el dominio simbólico o observacional. La verdad en el dominio simbólico no implica la verdad en el dominio observacional.

La separación del dominio es un principio básico de EV. La misma proposición puede tener diferentes valores de verdad en diferentes dominios. Cada uno es evaluado independientemente.

### A.10 Generación de entidades de procesos

Fórmula: `Flow(σ) → ProcessNode(σ)`

Nota de idioma natural:

Considerar: Un proceso visible públicamente.

`ProcessNode(σ)` : Procesamiento de los nodos físicos generados por Flow.

El proceso debe tener tiempo de extenderse y su duración debe ser una zona.

Los procesos no pueden separarse sin perder su modo de existencia.

El proceso debe revisarse a través de la anticircuralidad.

Presentación completa: Un proceso continuo de observación pública, marcado por Flow como un nodo físico de proceso sin desegregación y sin pérdida de su modo de existencia.

Posicionamiento teórico: Meta-mapa para procesos continuos. Relleno de las áreas de dispersión preestablecidas. Sólo los procesos en el dominio Entity son manejados por el canal independiente del dominio de observación.

## Apéndice B Glosario de términos clave

Procedimiento de adopción de decisiones:

Valor verdadero: La proposición está realmente en existencia en dimensiones y tiempos especificados. Se divide el valor de la verdad y fue testigo de la verdad.

La aceptación es la misma: una entidad cuya vida se llama Verdadera, y sólo cuando está en existencia.

Fórmula de decisión completa: Incluye tiempo de presencia y observación, la producción fue testigo de la verdad.

Axioma anticircuralidad: la cadena de dependencias no puede formar un anillo cerrado.

Ineficacia lógica: la cadena de dependencia está cerrada y no entra en el canal de determinación.

Horarios: Tiempo de existencia, tiempo de observación, tiempo de determinación.

Tiempo de existencia: la ventana de tiempo real de la entidad.

Tiempo de observación: la entidad es nombrada, observada y completada una ventana de tiempo para el anclaje.

Tiempo de decisión: El momento de ejecución de la decisión, registrada en metadatos, no entra en la condición de valor de verdad.

Realmente: anclaje establecido, conjunto de presencia, set de observación.

Falso: fundición, fracaso de las pruebas.

Indeterminado : crear relaciones no se puede establecer.

fuera del proceso de evaluación: establecimiento, presencia, observación incompleta y ninguna cadena de empuje Li validada.

Establecido : anclaje, existe y las observaciones no son completas, pero hay una cadena de empuje Li validada.

Verdad testimoniada: La salida real del VE cumple las tres condiciones de anclaje, existencia y observación.

En forma, valor de verdad: la correspondencia potencial que puede existir en el dominio Entidad, independiente del observador, VE no produce y no entra en el canal de determinación.

Persistencia: Por el momento, el futuro puede seguir siendo real, pero debe ser verificada en tiempo real.

True value report: a verifiable record containing the verdict, anchoring path, timestamp, version number.

Prueba de existencia: Fase II del procedimiento de determinación, que examina si la entidad que está sujeta a anclaje existe efectivamente dentro de las dimensiones y el tiempo especificados.

Haschain: la proposición P tiene una cadena de extrapolación Li validada rastreable en la dimensión D

Dominio:

Dominio de la Entidad: una entidad PHYSICAL verificable públicamente y una entidad teórica.

Dominio simbólico: idiomas, símbolos, reglas, sistemas conceptuales.

Dominio observacional: La primera persona se refiere a las dimensiones de la experiencia directamente visible.

Dominio del Real: un superávit que no se ha agotado desde la decisión de tercer nivel.

Separación del dominio: salida de valor de la verdad de tres niveles independiente, no fusionado, no sobrescrito.

Tres Límites Independientes: La misma proposición puede variar en diferentes dimensiones.

Entidad y estructura:

La suma de la entidad PHYSICA.

RB: La suma de la entidad natural, un mapa extraído del objeto.

Fisibilidad: una entidad que existe independientemente del observador, que en sí misma es también pisicidad.

Un mapa tomado de una ENTIDAD PHYSICAL, dependiente de la PHYSICITY.

Validated Li: llevar la entidad retroactiva de fenómenos.

Símbolo puro: falta de construcción de símbolos de fenómenos.

Caín de fenómenos: un enlace que consiste en eventos observados independientemente.

Sendero de Anclaje: El título apunta a la entidad ' s ruta rastreable.

Subconjunto de Li: una colección formada por la atribución de nodos.

Tangentes multidimensionales: el mismo objeto está dividido por diferentes dimensiones subconjunto de cadena Li.

Hipergrafía de la verdad:

Hipergrafía verdadera: una estructura de mapas de crecimiento ligada por Wu-Li raíz siguiente, hiperedge como conexión, meta-mapper como reglas para la generación y evaluación de la verdad.

Nodo: Marcadores físicos independientes generados por operaciones discretas.

Nodo de Fisibilidad: representa el nodo físico.

Nodo de entidad teórica: en nombre de la teorética.

Hidrodge: conector N-meta que conecta múltiples nodos.

Plantilla de relación: el tipo de estructura que lleva con usted.

Meta-mapa: El algoritmo generador más pequeño para el crecimiento de los espectros.

Discrepancias: Marcar entidades como nodos independientes.

Atributores: establecer una relación entre el nodo y el subconjunto de Li.

Generador abstracto: extraiga nueva aorticidad de múltiples nodos.

Generador lógico: Adquirir, negar.

Generador de relaciones: Encarcelación, interpretación.

Merger: Declaración de Equivalencia, consolidación de nodos.

algoritmos de compresión: timetamp, anticirculabilidad.

Genera limitaciones de legitimidad: la comprobación a través de la cual se debe generar la acción.

El primer camino de generación sexual: el proceso de generación de la cadena de fenómenos a Li validada.

Generación transversal: conecta nodos de diferentes dimensiones a través de intermediarios.

Brokers of phenomenon: touching chain of phenomenon at least two dimensions.

Nuevo subconjunto de Li: tiene subconjunto existente de Li que crea una nueva estructura de clasificación cuando el nuevo fenómeno no puede ser cubierto.

Repositorio verdadero y ecología distribuida:

La verdad repositiry: la capa de memoria que almacena los registros del dominio Entity y el anclaje de dominio simbólico.

Registros de anclaje: estado de una entidad o relación en dimensiones especificadas.

Control de la versión: Añadir versión antigua y no superada marcada como histórica.

Nodo de raíz: un mecanismo mecánico para reunir, compilar y distribuir hipergrafía de la verdad.

Nodo VEAI: un nodo operativo autofuncional con reglas de semilla.

Mesa redonda: Acuerdo de interobservación para rastrear el camino entre los nodos.

Marca de discrepancias: No consistente entre nodos en los registros y no adjudicados.

Fork de nodo: Normalidad de la determinación entre los nodos.

Alineación de la versión: No hay armonización vinculante a través de alineación retroactiva.

Base de datos externa: minas de americio alto almacenadas con materias primas.

Mecanismo de auto-emergencia: las estructuras de macromapa crecen a partir de acciones de generación de nodos locales.

Ecología cognitiva distributiva: una red de lectura compuesta por nodos raíz y nodos VEAI.

Integración de la LLM:

Incrustación espacial vectorial de alta dimensión: cartografía de la espectroestructura al vector espacial potencial LLM.

Símbolos numéricos Motor lógico: LLM Generation Candidate, motor simbólico realiza el anclaje Test.

capa de prueba de anclaje de salida: Ejecutar la determinación de las afirmaciones fácticas antes de la salida.

## Apéndice C El procedimiento VE en siete pasos

Esta secuencia guía la aplicación de VE. Cada decisión es una operación distinta, verificable y debe realizarse.

Proposición de entrada P

Paso 1. Comprobación de circularidad

Trazar las dependencias de la proposición de regreso a sus orígenes y buscar bucles.

Si la cadena está totalmente cerrada sin un anclaje externo, informe “lógicamente inválido” y deténgase.

Si está abierto o tiene un anclaje externo, continúe.

Paso 2. Descomponer la aserción

Split P en afirmaciones atómicas de prueba independiente A1, A2, ..., An.

Cada una identifica una sola entidad o estructura relacional.

Paso 3. Buscar un ancla para cada aserción atómica

En la dimensión D en el momento T, busque la entidad E a la que se refiere la afirmación.

Si no se puede establecer ningún ancla, informe “no determinado por el anclaje fallido”.

Si el anclaje tiene éxito, continúe.

Paso 4. Existencia de prueba

Compruebe si E existe en `T_exist` .

Si E no existe, el resultado es «falso».

Si E existe, continúe.

Paso 5. Compruebe las condiciones de observación

Compruebe si se ha observado E en `T_observe` .

Si se ha observado E, el resultado es «verdadero» (verdad atestiguada).

De lo contrario, compruebe una cadena de inferencia rastreable desde Li validada (HasChain).

Si existe esta cadena, se suspende el juicio.

En caso contrario, indicar «fuera del proceso de evaluación».

Paso 6. Recoger los resultados por dominio

Para las proposiciones que implican múltiples dominios (Entidad, Símbolo y Observación), repita el procedimiento para cada uno de forma independiente.

Informe cada resultado por separado. Mantenga todos los resultados sin fusionarlos o sobreescribiéndolos.

Paso 7. Publicar el informe

Incluya la proposición, afirmaciones atómicas, juicios por dominio, vías de anclaje, las tres marcas temporales, versión e instrucciones para revisión independiente.

Grabación `T_judge` en los metadatos. No juega parte en las condiciones de la verdad.

Notas

Solo la persona que vive la experiencia puede confirmarla. Los demás deben indicar «indeterminado por falta de autoridad para juzgar».

Posible persistencia de la verdad con el tiempo es una propiedad de un verdadero juicio. Requiere la verificación continua y no tiene un estado de salida separado.

## Declaración sobre las fuentes

La estructura teórica y los procedimientos de determinación interna descritos en este Libro Blanco se utilizan como herramientas básicas para la expresión de ingeniería. El procedimiento de decisión es la función del VE para convertir la descomposición, anclaje y existencia del proceso de determinación en un registro verificable. Permite que la estructura teórica de VE sea claramente expresada e independientemente llamada a nivel de ingeniería.

El marco teórico central de este Libro Blanco es construido independientemente por los autores desde dentro. En el curso de la introspección, el autor realizó varias interacciones lógicas y calibraciones estructurales con el modelo AI. AI participa sólo como un nodo auxiliar para la interacción lógica y la colación de texto, sin intervención en los pensamientos teóricos anteriores, la generación de sistemas de axioma y la extrapolación de estructuras inferiores. Todo el cuerpo del axioma, el proceso de adjudicación y la estructura subyacente de la doctrina se hacen independientemente y firman por los autores.

En su formación, la doctrina se inspiró en una estructura de tres niveles de Lacan más que en una referencia textual. Los modelos cuadrilaterales (dominio de Entidad, dominio simbólico, dominio observacional, dominio del Real) son re-ingeniería dinámica y extensiones de ingeniería a ellos.

Este Libro Blanco no está acompañado por una lista de referencias. Su legitimidad no se deriva de un respaldo autorizado de la cadena académica de referencia, sino más bien de la aplicabilidad y verificabilidad del procedimiento de adjudicación. Todo sujeto independiente (nodo independiente) puede volver a evaluar una determinación y confirmar la coherencia de su producción de acuerdo con el procedimiento de decisión definido en este Libro Blanco.

Autor: P. Wang.

Proyecto Anchor: https://github.com/PingWang-1984/ve-whitepaper

Versión 1.1.1 (texto chino de referencia 1.0.4)

Fecha de publicación 2026-12-17

## Derechos de autor y licencias

© 2026 P. Wang. Reservas de algunos derechos.

Este documento está en modo multilicenciado. Seleccione el protocolo según su escenario de uso:

1. Uso universal / de código abierto: Adopt [Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/) Permiso.

Usted es libre de copiar, distribuir, adaptar y reproducir un documento, incluso para uso comercial, pero debe firmar y compartir derivados de la misma manera.

2. Uso académico. Ver el [Academic Use Agreement](../Academic-Use-Agreement.md) para una exención limitada de ShareAlike en investigación, enseñanza y publicación.

3. Uso comercial. Contactar con el autor sobre [commercial licensing](../COMMERCIAL.md) para su inclusión en productos comerciales cerrados o para términos separados sin la condición de ShareAlike.

_Otros organizadores https://creativecommons.org/licenses/by-sa/4.0/

Información de contacto:

- Problemas GitHub: https://github.com/PingWang-1984/ve-whitepaper/issues

- Correo electrónico: 198914151+PingWang-1984@users.noreply.github.com
