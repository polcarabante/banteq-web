import {fixture} from './fixture.mjs';
import {informe} from '../lib/core-informe.mjs';
const a=fixture().answers;
a.r.E1='Luma Talleres · Ejemplo ficticio';a.persona.puesto='Dirección';
const rutas=[
 ['marketing','Formulario web','Marketing',['Recibir solicitud','Revisar el canal de origen','Asignar a Ventas']],
 ['ventas','Presupuesto','Comercial',['Revisar solicitud','Preparar presupuesto','Confirmar aceptación','Abrir orden de trabajo']],
 ['entrega','Entrega del pedido','Taller',['Planificar trabajo','Preparar pedido','Verificar calidad','Registrar entrega']],
 ['administracion','Factura de proveedor','Administración',['Recibir factura','Contrastar con el pedido','Aprobar pago','Registrar en el ERP','Archivar justificante']]
];
for(const [k,nombre,rol,steps] of rutas){
 const pasos=steps.map((que,i)=>({que,quienNombre:rol,...(k==='administracion'&&i===1?{decide:true,decision:'¿Coincide el importe?',siNo:'Solicitar una factura corregida'}:{})}));
 a.areas[k]={responsableNombre:rol,procesos:[{nombre,pasos,inicio:[steps[0]],fin:[steps.at(-1)],necesita:[k==='administracion'?'Factura y pedido':'Solicitud y referencia']}],core:{'0-0':steps.join(' → ')}};
}
a.areas.administracion.core={
 '0-3':'12','0-4':'Dirección supervisa Administración y Taller.','0-5':'Administración registra las facturas y Dirección autoriza los pagos.',
 '1-0':['ERP o software de gestión','Correo electrónico'],'1-2':'Necesito consultarlo','1-3':'Parcialmente','1-4':'76–100 %',
 '2-0':'Algunos procesos','2-1':rutas[3][3].join(' → '),'2-2':'Digital pero manual','2-3':'Impacto alto','2-4':'Solo Dirección puede aprobar pagos.',
 '3-0':'Registrar facturas, comprobar duplicados y localizar justificantes.','3-1':'Copiar importes desde PDF al ERP.','3-2':'Los pagos esperan la aprobación de Dirección.','3-3':'6','3-4':'Extraer datos para revisión.',
 '4-0':'48','4-1':'72','4-2':'8','4-3':'Tiempo medio de registro según el ERP en noviembre.','4-4':'2 días','4-5':'Administración registra y archiva. Dirección aprueba.','4-6':'Sí, hay picos','4-7':'El volumen se duplica a final de mes.',
 '5-0':'No, aún no','5-2':['Falta de tiempo'],'6-0':'Registrar cada factura el mismo día.','6-1':'Conservar el ERP actual.','6-2':['No estoy seguro'],'6-3':'Básicas o informales','6-4':'Accesos por función. Falta comprobar la recuperación.','6-5':'Dirección',
 '7-0':'Retrasos en la aprobación de pagos.','7-1':'Saber qué pasos simplificar primero.','7-2':'Se prevé revisar el proceso en enero.'
};
console.log(JSON.stringify(informe(a)));
