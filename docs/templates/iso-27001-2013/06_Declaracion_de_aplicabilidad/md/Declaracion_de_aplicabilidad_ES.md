> **Encabezado:** `[nombre de la organización]` | `[nivel de confidencialidad]`

**[logo de la organización][^c3]**

**[nombre de la organización]**

# DECLARACIÓN DE APLICABILIDAD[^c1][^c2]

| Campo | Valor |
| --- | --- |
| Código[^c4]: |  |
| Versión: |  |
| Fecha de la versión: |  |
| Creado por: |  |
| Aprobado por: |  |
| Nivel de confidencialidad: |  |

---

## Historial de modificaciones

| **Fecha** | **Versión** | **Creado por** | **Descripción de la modificación** |
| --- | --- | --- | --- |
| DD-MM-AAAA | 0.1 | Dejan Kosutic | Descripción básica del documento |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## Tabla de contenido

- [1. Objetivo, alcance y usuarios](#1-objetivo-alcance-y-usuarios) *(pág. 3)*
- [2. Documentos de referencia](#2-documentos-de-referencia) *(pág. 3)*
- [3. Aplicabilidad de los controles](#3-aplicabilidad-de-los-controles) *(pág. 3)*
- [4. Aceptación de los riesgos residuales](#4-aceptación-de-los-riesgos-residuales) *(pág. 24)*
- [5. Validez y gestión de documentos](#5-validez-y-gestión-de-documentos) *(pág. 24)*

---

## 1. Objetivo, alcance y usuarios

El objetivo del presente documento es definir qué controles son adecuados para implementar en [nombre de la organización], cuáles son los objetivos de esos controles y cómo se implementan. También tiene como objetivo aprobar riesgos residuales y aprobar formalmente la implementación de los controles mencionados.

Este documento incluye todos los controles detallados en el Anexo A de la norma ISO 27001.  Los controles se aplican a todo el alcance del Sistema de gestión de seguridad de la información (SGSI).

Los usuarios de este documento son todos empleados de [nombre de la organización] que cumplen una función dentro del SGSI.

## 2. Documentos de referencia

- Norma ISO/IEC 27001, capítulo 6.1.3 d)
- Política de seguridad de la información
- Metodología de evaluación y tratamiento de riesgos
- Informe de evaluación y tratamiento de riesgos

## 3. Aplicabilidad de los controles

Son aplicables los siguientes controles del Anexo A de la norma ISO 27001:

| ID | Controles según la norma ISO/IEC 27001 | Aplicabilidad (SÍ/NO) | Justificación de elección/ no elección[^c5] | Objetivos del control[^c6] | Método de implementación[^c7] | Estado[^c8] |
| --- | --- | --- | --- | --- | --- | --- |
| A.5 | Políticas de seguridad de la información |  |  |  |  |  |
| A.5.1 | Dirección de la gerencia para la seguridad de la información |  |  |  |  |  |
| A.5.1.1 | Políticas para seguridad<br>de la información |  |  |  | Todas las políticas indicadas bajo esta columna |  |
| A.5.1.2 | Revisión de políticas<br>para seguridad<br>de la información |  |  |  | Cada política tiene un propietario designado que debe revisar el documento según un intervalo planificado |  |
| A.6 | Organización de la seguridad de la información |  |  |  |  |  |
| A.6.1 | Organización interna |  |  |  |  |  |
| A.6.1.1 | Roles y responsabilidades<br>sobre seguridad de la información |  |  |  | Las responsabilidades sobre seguridad de la información se detallan en varios documentos del SGSI  Si es necesario, el [cargo] define responsabilidades adicionales |  |
| A.6.1.2 | Segregación de deberes |  |  |  | Cualquier actividad que incluya información sensible es aprobada por una persona e implementada por otra |  |
| A.6.1.3 | Contacto con autoridades |  |  |  | [Estrategia de continuidad del negocio], [Plan de respuesta a los incidentes][^c9] |  |
| A.6.1.4 | Contacto con grupos<br>de interés especial |  |  |  | El [cargo] es el responsable de supervisar [detallar los nombres de grupos de interés y foros de seguridad][^c10] |  |
| A.6.1.5 | Seguridad de la información<br>en gestión de proyectos |  |  |  | El gerente de proyecto debe incluir las reglas correspondientes sobre seguridad de la información en cada proyecto |  |
| A.6.2 | Dispositivos móviles y tele-trabajo |  |  |  |  |  |
| A.6.2.1 | Política sobre dispositivos móviles |  |  |  | [Política de uso aceptable] / [Política sobre computación móvil y tele-trabajo], [Política Trae tu propio dispositivo (BYOD)] |  |
| A.6.2.2 | Tele-trabajo |  |  |  | [Política de uso aceptable] / [Política sobre computación móvil y tele-trabajo] |  |
| A.7 | Seguridad relacionada con el personal |  |  |  |  |  |
| A.7.1 | Antes del empleo |  |  |  |  |  |
| A.7.1.1 | Selección |  |  |  | El [cargo] verifica a cada candidato [describir el método para las verificaciones; por ej., revisando el CV, poniéndose en contacto con empleadores anteriores, verificando antecedentes penal, situación financiera, etc.]; [Política de seguridad para proveedores] |  |
| A.7.1.2 | Términos y condiciones<br>de empleo |  |  |  | Todos los empleados firman la [Declaración de aceptación de los documentos del SGSI] y la [Declaración de confidencialidad]; [Política de seguridad para proveedores] |  |
| A.7.2 | Durante el empleo |  |  |  |  |  |
| A.7.2.1 | Gestión de responsabilidades |  |  |  | La dirección exige activamente que todos los empleados, proveedores y socios implementen todas las reglas del SGSI |  |
| A.7.2.2 | Concienciación, educación<br>y capacitación sobre<br>Seguridad de la información |  |  |  | Política de seguridad de la información, Plan de capacitación y concienciación, [Política de seguridad para proveedores] |  |
| A.7.2.3 | Proceso disciplinario |  |  |  | [Procedimiento para gestión de incidentes], [Declaración de aceptación de los documentos del SGSI] |  |
| A.7.3 | Terminación o cambio del empleo |  |  |  |  |  |
| A.7.3.1 | Terminación o cambio<br>de responsabilidades del empleo |  |  |  | Todos los acuerdos con proveedores y socios contienen cláusulas que siguen vigentes después de finalizado el empleo, como también las [Declaraciones de confidencialidad] firmadas con los empleados. |  |
| A.8 | Gestión de activos |  |  |  |  |  |
| A.8.1 | Responsabilidad sobre los activos |  |  |  |  |  |
| A.8.1.1 | Inventario de activos |  |  |  | [Inventario de activos], [Política de clasificación de la información] |  |
| A.8.1.2 | Propiedad de los activos |  |  |  | [Inventario de activos], [Política de uso aceptable] |  |
| A.8.1.3 | Uso aceptable de los<br>activos |  |  |  | [Política de Uso aceptable] |  |
| A.8.1.4 | Devolución de activos |  |  |  | [Política de Uso aceptable], [Política de seguridad para proveedores] |  |
| A.8.2 | Clasificación de la información |  |  |  |  |  |
| A.8.2.1 | Clasificación de la información |  |  |  | [Política de Clasificación de la Información] |  |
| A.8.2.2 | Etiquetado de la información |  |  |  | [Política de Clasificación de la Información] |  |
| A.8.2.3 | Manejo de activos |  |  |  | [Política de Clasificación de la Información] |  |
| A.8.3 | Gestión de medios |  |  |  |  |  |
| A.8.3.1 | Gestión de medios<br>removibles |  |  |  | [Política de Clasificación de la Información] |  |
| A.8.3.2 | Eliminación de medios |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de eliminación y destrucción] |  |
| A.8.3.3 | Transferencia de medios físicos |  |  |  | [Política de Clasificación de la Información] |  |
| A.9 | Control de acceso |  |  |  |  |  |
| A.9.1 | Requisitos comerciales para el control de acceso |  |  |  |  |  |
| A.9.1.1 | Política de control de acceso |  |  |  | [Política de control de acceso] |  |
| A.9.1.2 | Acceso a redes y a servicios de red |  |  |  | [Política de control de acceso] |  |
| A.9.2 | Gestión de acceso del usuario |  |  |  |  |  |
| A.9.2.1 | Registro de usuarios y<br>baja |  |  |  | [Política de control de acceso] / [Política de claves] |  |
| A.9.2.2 | Concesión de acceso de usuarios |  |  |  | [Política de control de acceso] / [Política de claves] |  |
| A.9.2.3 | Gestión de derechos de<br>acceso privilegiado |  |  |  | [Política de control de acceso] |  |
| A.9.2.4 | Gestión de información secreta<br>de autenticación<br>de usuarios |  |  |  | [Política de control de acceso] / [Política de claves] |  |
| A.9.2.5 | Revisión derechos de acceso<br>del usuario |  |  |  | [Política de control de acceso] |  |
| A.9.2.6 | Eliminación o ajuste<br>de derechos de acceso |  |  |  | [Política de control de acceso] |  |
| A.9.3 | Responsabilidades del usuario |  |  |  |  |  |
| A.9.3.1 | Uso de información secreta<br>de autenticación |  |  |  | [Política de uso aceptable], [Política de control de acceso] / [Política de claves] |  |
| A.9.4 | Control de acceso a aplicaciones y sistemas |  |  |  |  |  |
| A.9.4.1 | Restricción al acceso<br>a la información |  |  |  | [Política de control de acceso] / [Política de clasificación de la información] |  |
| A.9.4.2 | Procedimientos de registro en el terminal |  |  |  | Existe un proceso de registro seguro para todos los ordenadores de la red |  |
| A.9.4.3 | Sistema de gestión<br>de claves |  |  |  | [Política de control de acceso] / [Política de claves] |  |
| A.9.4.4 | Uso de programas de utilidad<br>privilegiada |  |  |  | Solamente el [cargo] tiene derecho para usar programas de utilidad privilegiada |  |
| A.9.4.5 | Control de acceso al código<br>fuente del programa |  |  |  | El código fuente del programa se archiva [describir la implementación técnica] y solamente el [cargo] tiene derechos de acceso |  |
| A.10 | Criptografía |  |  |  |  |  |
| A.10.1 | Controles criptográficos |  |  |  |  |  |
| A.10.1.1 | Política del uso de<br>controles criptográficos |  |  |  | [Política del uso de controles criptográficos] |  |
| A.10.1.2 | Gestión clave |  |  |  | [Política del uso de controles criptográficos] |  |
| A.11 | Seguridad física y del entorno |  |  |  |  |  |
| A.11.1 | Áreas seguras |  |  |  |  |  |
| A.11.1.1 | Perímetro de<br>seguridad física |  |  |  | Las áreas con información sensible están protegidas [describir cómo, con paredes, etc.] |  |
| A.11.1.2 | Controles de entrada físicos |  |  |  | El acceso a las áreas seguras de la organización deben estar controladas [describir cómo: tarjetas de acceso, entrada principal con guardia, etc.] |  |
| A.11.1.3 | Seguridad de oficinas<br>habitaciones e instalaciones |  |  |  | No se puede acceder a las instalaciones desde áreas públicas y las áreas seguras no son visibles para personas ajenas a la empresa |  |
| A.11.1.4 | Protección ante<br>amenazas externas y<br>ambientales |  |  |  | Hay un sistema de alarma instalado y conectado al centro de monitoreo de [nombre del proveedor del servicio de seguridad]; hay cámaras de vigilancia instaladas; está implementada la protección contra incendios [describir cómo] y contra inundaciones [describir cómo] |  |
| A.11.1.5 | Trabajo en áreas<br>seguras |  |  |  | [Procedimientos para trabajo en áreas seguras] |  |
| A.11.1.6 | Áreas de entrega<br>y carga |  |  |  | Las áreas de acceso público son controladas [describir cómo] y las áreas de carga y descarga [indicar cuáles] están controladas [describir cómo] |  |
| A.11.2 | Equipos |  |  |  |  |  |
| A.11.2.1 | Ubicación y protección del equipo |  |  |  | Todo el equipamiento está ubicado en un área físicamente protegida, y el equipamiento altamente sensible [indicar cuál] está ubicado en [nombre del área segura; por ej., sala de servidores] |  |
| A.11.2.2 | Servicios públicos |  |  |  | Los aparatos de alimentación continua  [indicar cuáles; por ej., dispositivos de UPS, generadores de electricidad, etc.] están instalados para [indicar para qué equipos de TI y de otra clase] |  |
| A.11.2.3 | Seguridad en el cableado |  |  |  | Los cables de energía y de datos están instalados dentro de áreas seguras de la organización y, donde no fue posible, están protegidos [indicar cómo] |  |
| A.11.2.4 | Mantenimiento de equipo |  |  |  | El [cargo] debe llevar un registro de mantenimiento de todos los equipos, según las instrucciones del fabricante; y debe garantizar el mantenimiento en tiempo y forma |  |
| A.11.2.5 | Eliminación de activos |  |  |  | [Política de Uso aceptable] |  |
| A.11.2.6 | Seguridad de equipos y activos<br>fuera de las instalaciones |  |  |  | [Política de uso aceptable] / [Política sobre computación móvil y tele-trabajo] |  |
| A.11.2.7 | Eliminación segura o re-uso del equipo |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de eliminación y destrucción] |  |
| A.11.2.8 | Equipo de usuario<br>desatendido |  |  |  | [Política de uso aceptable] / [Política de pantalla y escritorio limpio] |  |
| A.11.2.9 | Política de pantalla y escritorio limpio |  |  |  | [Política de uso aceptable] / [Política de pantalla y escritorio limpio] |  |
| A.12 | Seguridad operativa |  |  |  |  |  |
| A.12.1 | Procedimientos y responsabilidades operativos |  |  |  |  |  |
| A.12.1.1 | Procedimientos operativos<br>documentados |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] |  |
| A.12.1.2 | Gestión de cambios |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de gestión de cambio] |  |
| A.12.1.3 | Gestión de capacidad |  |  |  | El [cargo] es el responsable de supervisar el uso de los activos de TIC y de planificar la capacidad necesaria |  |
| A.12.1.4 | Separación de ambientes<br>de desarrollo, prueba<br>y operativo |  |  |  | Los sistemas de desarrollo, de pruebas y operacionales están separados[^c11] |  |
| A.12.2 | Protección contra software malicioso |  |  |  |  |  |
| A.12.2.1 | Controles contra software malicioso |  |  |  | La herramienta utilizada es [indicar la herramienta que se utiliza], [Política de uso aceptable] |  |
| A.12.3 | Copias de seguridad |  |  |  |  |  |
| A.12.3.1 | Copia de seguridad de la información |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de creación de copias de seguridad], [Política de uso aceptable] |  |
| A.12.4 | Registros y supervisión |  |  |  |  |  |
| A.12.4.1 | Registro de eventos |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] |  |
| A.12.4.2 | Protección de la información del registro |  |  |  | Los registros no pueden ser eliminados sin el permiso otorgado por la persona autorizada[^c12] |  |
| A.12.4.3 | Registros del administrador<br>y operador |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] |  |
| A.12.4.4 | Sincronización de relojes |  |  |  | Los relojes de los sistemas en todos los ordenadores están sincronizados [indicar cómo están sincronizados y con qué fuente horaria correcta] |  |
| A.12.5 | Control del software operacional |  |  |  |  |  |
| A.12.5.1 | Instalación de software<br>en sistemas<br>operativos |  |  |  | [Política de Uso aceptable] |  |
| A.12.6 | Gestión de vulnerabilidad técnica |  |  |  |  |  |
| A.12.6.1 | Gestión de vulnerabilidades<br>técnicas |  |  |  | El [cargo] es el responsable de supervisar todas las vulnerabilidades de las aplicaciones y de los demás sistemas, y el [cargo] debe escoger las medidas que se tomarán en caso que se identifiquen nuevas vulnerabilidades |  |
| A.12.6.2 | Restricciones sobre<br>instalación de software |  |  |  | [Política de Uso aceptable] |  |
| A.12.7 | Consideraciones de auditoría de los sistemas de información |  |  |  |  |  |
| A.12.7.1 | Controles de auditoría<br>sobre sistemas de información |  |  |  | Cada auditoría se planifica y coordina con la dirección; las auditorías se realizan solamente con derechos de acceso de sólo lectura |  |
| A.13 | Seguridad de las comunicaciones |  |  |  |  |  |
| A.13.1 | Gestión de seguridad de red |  |  |  |  |  |
| A.13.1.1 | Controles de red |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] |  |
| A.13.1.2 | Seguridad de los<br>servicios de red |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] |  |
| A.13.1.3 | Segregación en redes |  |  |  | La red se separa de la siguiente manera: [indicar qué segmentos de la red están separados, indicar si la separación es física o lógica] |  |
| A.13.2 | Políticas y procedimientos para |  |  |  |  |  |
| A.13.2.1 | Políticas y procedimientos para<br>transferencia de la información |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de transferencia de la Información], [Política Trae tu propio dispositivo (BYOD)] |  |
| A.13.2.2 | Acuerdos sobre transferencia<br>de información |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de transferencia de la información] |  |
| A.13.2.3 | Mensajes electrónicos |  |  |  | [Política de clasificación de la información], [Política de uso aceptable] |  |
| A.13.2.4 | Acuerdos de confidencialidad<br>y no divulgación |  |  |  | El formulario [Declaración de confidencialidad] es predefinido |  |
| A.14 | Adquisición, desarrollo y mantenimiento de sistemas |  |  |  |  |  |
| A.14.1 | Requisitos de seguridad de los sistemas de la información |  |  |  |  |  |
| A.14.1.1 | Análisis de requerimientos<br>y especificaciones para<br>seguridad de la información |  |  |  | Al adquirir nuevos sistemas de información o al cambiar los vigentes, el [cargo] debe documentar los requisitos de seguridad en la [Especificación de requerimientos de seguridad] |  |
| A.14.1.2 | Seguridad de servicios<br>de aplicación<br>en redes públicas |  |  |  | [Política de desarrollo seguro] |  |
| A.14.1.3 | Protección de transacciones<br>de servicios de aplicaciones |  |  |  | [Política de desarrollo seguro] |  |
| A.14.2 | Seguridad en procesos de desarrollo y soporte |  |  |  |  |  |
| A.14.2.1 | Política de desarrollo seguro |  |  |  | [Política de desarrollo seguro] |  |
| A.14.2.2 | Procedimientos para<br>control de cambios |  |  |  | [Política de desarrollo seguro] |  |
| A.14.2.3 | Revisión técnica de<br>aplicaciones luego de<br>cambios en la plataforma<br>operativa |  |  |  | El [cargo] es el responsable de supervisar y probar todas las aplicaciones luego de aplicar cambios en los sistemas operativos pero antes de que sean puestos en producción |  |
| A.14.2.4 | Restricciones sobre<br>cambios a paquetes<br>de software |  |  |  | [Procedimientos operativos para tecnología de la información y de la comunicación] / [Política de gestión de cambio] |  |
| A.14.2.5 | Principios de ingeniería<br>para sistema seguro |  |  |  | [Política de desarrollo seguro] |  |
| A.14.2.6 | Ambiente de<br>desarrollo seguro |  |  |  | [Política de desarrollo seguro] |  |
| A.14.2.7 | Desarrollo externalizado |  |  |  | [Política de seguridad para proveedores], [Política de desarrollo seguro] |  |
| A.14.2.8 | Prueba de seguridad del sistema |  |  |  | [Política de desarrollo seguro] |  |
| A.14.2.9 | Prueba de aceptación<br>del sistema |  |  |  | [Política de desarrollo seguro] |  |
| A.14.3 | Datos de prueba |  |  |  |  |  |
| A.14.3.1 | Protección de datos de prueba |  |  |  | [Política de desarrollo seguro] |  |
| A.15 | Relaciones con proveedores |  |  |  |  |  |
| A.15.1 | Seguridad de la información en las relaciones con proveedores |  |  |  |  |  |
| A.15.1.1 | Política de seguridad<br>de la información para<br>relaciones con proveedores |  |  |  | [Política de seguridad para proveedores] |  |
| A.15.1.2 | Tratamiento de la seguridad<br>en contratos con proveedores |  |  |  | [Política de seguridad para proveedores] |  |
| A.15.1.3 | Cadena de suministro<br>de tecnología de<br>información y comunicación |  |  |  | [Política de seguridad para proveedores] |  |
| A.15.2 | Gestión de servicio de entrega de proveedores |  |  |  |  |  |
| A.15.2.1 | Supervisión y revisión<br>de servicios de proveedores |  |  |  | [Política de seguridad para proveedores] |  |
| A.15.2.2 | Gestión de cambios en<br>los servicios de proveedores |  |  |  | [Política de seguridad para proveedores] |  |
| A.16 | Gestión de los incidentes de seguridad de la información |  |  |  |  |  |
| A.16.1 | Gestión de los incidentes y mejoras en la seguridad de la información |  |  |  |  |  |
| A.16.1.1 | Responsabilidades y<br>procedimientos |  |  |  | [Procedimiento para gestión de incidentes] |  |
| A.16.1.2 | Reporte de eventos<br>de seguridad |  |  |  | [Procedimiento para gestión de incidentes] |  |
| A.16.1.3 | Reporte de debilidades de<br>seguridad de la información |  |  |  | [Procedimiento para gestión de incidentes] |  |
| A.16.1.4 | Evaluación y decisión<br>sobre eventos de<br>seguridad de la información |  |  |  | [Procedimiento para gestión de incidentes] |  |
| A.16.1.5 | Respuesta a incidentes de<br>seguridad de la información |  |  |  | [Procedimiento para gestión de incidentes], [Plan de respuesta a los incidentes][^c13] |  |
| A.16.1.6 | Aprendizaje a partir<br>de los incidentes<br>en seguridad de la información |  |  |  | [Procedimiento para gestión de incidentes], [Procedimiento para medidas correctivas] |  |
| A.16.1.7 | Recolección de evidencia |  |  |  | [Procedimiento para gestión de incidentes] |  |
| A.17 | Aspectos de seguridad de la información en la gestión de continuidad del negocio |  |  |  |  |  |
| A.17.1 | Continuidad de seguridad de la información |  |  |  |  |  |
| A.17.1.1 | Planificación de continuidad<br>seguridad de la información |  |  |  | [Procedimiento para identificación de requisitos], [Política de continuidad del negocio], [Metodología para el análisis del impacto en el negocio], [Estrategia de continuidad del negocio] |  |
| A.17.1.2 | Implementación de continuidad de<br>seguridad de la información |  |  |  | [Plan de continuidad del negocio] |  |
| A.17.1.3 | Verificación, revisión y<br>evaluación de continuidad de<br>seguridad de la información |  |  |  | [Plan de mantenimiento y revisión del SGCN], [Plan de prueba y verificación], [Formulario de revisión postincidente] |  |
| A.17.2 | Redundancias |  |  |  |  |  |
| A.17.2.1 | Disponibilidad de instalaciones<br>para proceso de<br>información |  |  |  | [Estrategia de recuperación para infraestructura de TI] |  |
| A.18 | Cumplimiento |  |  |  |  |  |
| A.18.1 | Cumplimiento de requerimientos legales y contractuales |  |  |  |  |  |
| A.18.1.1 | Identificación de la legislación<br>aplicable y de<br>requerimientos contractuales |  |  |  | [Lista de requisitos legales, normativos, contractuales y de otra índole] |  |
| A.18.1.2 | Derechos de propiedad<br>intelectual |  |  |  | [Política de Uso aceptable] |  |
| A.18.1.3 | Protección de registros |  |  |  | [Procedimiento para control de documentos y registros],  [Política de desarrollo seguro] |  |
| A.18.1.4 | Privacidad y protección<br>de información personal<br>identificable |  |  |  | El [cargo] es el responsable de implementar los requerimientos legales relacionados con la protección de datos personales |  |
| A.18.1.5 | Regulación de controles<br>criptográficos |  |  |  | [Lista de requisitos legales, normativos, contractuales y de otra índole] / [Política del uso de controles criptográficos] |  |
| A.18.2 | Revisiones de seguridad de la información |  |  |  |  |  |
| A.18.2.1 | Revisión independiente de<br>seguridad de la información |  |  |  | [Procedimiento para auditoría interna], auditoría de certificación realizada por [nombre de la entidad de certificación] |  |
| A.18.2.2 | Cumplimiento de<br>políticas y normas de<br>seguridad |  |  |  | Todos los propietarios de activos de información, como también la dirección, revisan periódicamente la implementación de los controles de seguridad |  |
| A.18.2.3 | Revisión del cumplimiento<br>técnico |  |  |  | El [cargo] es el responsable de verificar que los sistemas de información cumplan técnicamente con los requerimientos de seguridad |  |

## 4. Aceptación de los riesgos residuales[^c14]

Debido a que no se han podido reducir todos los riesgos en el proceso de gestión de riesgos, por medio de la presente se aceptan todos los siguientes riesgos residuales:

1. Todos los riesgos con valor 0, 1 ó 2.
2. Los riesgos que no pudieron ser reducidos a los niveles mencionados en el punto anterior luego de la aplicación de los controles, de acuerdo con el siguiente cuadro:[^c15]

[Completar el cuadro con datos de todos los riesgos específicos que no son aceptables; utilizar el Cuadro de tratamiento de riesgos para tomar los datos].

| **Nro.** | **Nombre del activo** | **Propietario del activo** | **Amenaza** | **Vulnerabilidad** | **Nueva consecuencia** | **Nueva probabilidad** | **Riesgo residual** |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

## 5. Validez y gestión de documentos

Este documento es válido hasta el [fecha].

El propietario del presente documento es el [cargo], que debe verificar y, si es necesario, actualizar el documento por lo menos una vez al año[^c16] e inmediatamente después de las revisiones de evaluación de riesgos y de las actualizaciones del Cuadro de evaluación de riesgos y del Cuadro de tratamiento de riesgos.

Al evaluar la efectividad y adecuación de este documento, es necesario tener en cuenta los siguientes criterios:

- Cantidad de no conformidades debido métodos de implementación de controles específicos no definidos claramente.
- Cantidad de no conformidades debido a objetivos del control no definidos claramente.
- Cantidad de controles para los cuales no es posible medir el logro de objetivos.

[cargo][^c17]

[nombre]

_________________________

[firma][^c18]

---
> **Pie de página:** `Declaración de aplicabilidad` | `ver. [versión] del [fecha]` | `Página 2 de 25`
> *©2015 Plantilla para clientes de EPPS Services Ltd. www.iso27001standard.com, según Contrato de licencia.*

---
## Notas y comentarios de la plantilla

[^c1]: **Dejan Kosutic:** Para aprender a completar este documento consulte: este tutorial en vídeo “How to Write ISO 27001 Statement of Applicability”: - Si ha comprado el paquete, lo encontrará en el Portal del Cliente ISO 27001 & ISO 22301: [https://epps.customerhub.net/](https://epps.customerhub.net/) - Si usted no ha comprado el paquete, aquí encontrará una vista previa del tutorial: http://www.iso27001standard.com/learn-how-to-write-iso-27001-statement-of-applicability
[^c2]: **Dejan Kosutic:** Para ver cómo redactar la Declaración de aplicabilidad, lea este artículo: La importancia de la Declaración de aplicabilidad para ISO 27001 http://www.iso27001standard.com/blog/2011/04/18/the-importance-of-statement-of-applicability-for-iso-27001/
[^c3]: **Dejan Košutić:** Se deben completar todos los campos de este documento que estén marcados con corchetes [ ].
[^c4]: **Dejan Košutić:** El sistema de codificación del documento debe coincidir con el sistema actual de codificación de documentos de la organización. En el caso que no exista ese sistema, se puede eliminar esta línea.
[^c5]: **Dejan:** Según los resultados de la evaluación de riesgos, obligaciones contractuales y legales.
[^c6]: **Dejan:** Deberían ser definidos para cada uno de sus controles y deberían ser cuantificables; sin embargo, también puede copiar objetivos detallados en categorías de cláusulas del Anexo A. Dejar en blanco si el control está marcado como no aplicable.
[^c7]: **Dejan Košutić:** Método de implementación: especificar documentación, control técnico o describir el proceso. Dejar en blanco si el control está marcado como no aplicable. Este cuadro detalla los documentos de este Paquete que son importantes para cada control; si no hay documentos importantes para el control, se sugiere una descripción del proceso. Si se indican dos documentos con el símbolo de barra ("/") significa que usted debe escoger el primer o segundo documento. Si se indican dos documentos con coma (",") significa que usted debe implementar ambos documentos para un determinado control. El documento denominado "Lista de documentos" detalla todos los documentos del Paquete junto con una observación sobre si ese documento es obligatorio o no según la norma.
[^c8]: **Dejan Kosutic:** Indica el estado de la implementación; por ejemplo, "Planificado", "Parcialmente implementado", "Totalmente implementado". Dejar en blanco si el control está marcado como no aplicable.
[^c9]: **Dejan Košutić:** Si no se incluye la continuidad del negocio en el proyecto ISO 27001, reemplazar este texto indicando quién es el responsable del contacto con la policía, los bomberos, etc.
[^c10]: **Dejan Košutić:** Es posible asignar diferentes grupos de interés a diferentes cargos, según la especialización del trabajo.
[^c11]: **Dejan Košutić:** Si fuera necesario, se puede agregar una descripción técnica de cómo se separan estos ambientes y también se pueden detallar los criterios utilizados para pasar de un ambiente de desarrollo a uno de prueba y de éste a uno operativo.
[^c12]: **Dejan Košutić:** Si fuera necesario, agregar protección criptográfica, restricciones de acceso de acuerdo con la Política de control de acceso, etc.
[^c13]: **Dejan Košutić:** Escribir esto sólo si la gestión de la continuidad del negocio está incluida en ISO 27001.
[^c14]: **Dejan Košutić:** La aceptación de los riesgos residuales debe realizarse de acuerdo con la Metodología de evaluación y tratamiento de riesgos.
[^c15]: **Dejan Košutić:** Borrar este texto y el cuadro si no existen riesgos residuales con valores 3 y 4.
[^c16]: **Dejan Košutić:** Esto es sólo una recomendación; ajustar la frecuencia según sea necesario.
[^c17]: **Dejan Kosutic:** La Declaración de aplicabilidad debe ser aprobada por los propietarios de los riesgos o por la alta dirección en nombre de los propietarios de los riesgos.
[^c18]: **Dejan Košutić:** Sólo es necesario si el Procedimiento para control de documentos y registros establece que los documentos en papel deben ser firmados.
