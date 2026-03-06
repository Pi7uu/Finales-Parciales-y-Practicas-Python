document.addEventListener('DOMContentLoaded', () => {
  const formulario = document.getElementById('registroForm');

  formulario.addEventListener('submit', function(event) {
    event.preventDefault(); // Prevenir que el formulario se envíe

    // Crear el objeto FormData con los datos del formulario
    const datosFormulario = new FormData(formulario);
    const datosFinales = {};

    // Convertir los datos del formulario a un objeto
    datosFormulario.forEach((valor, clave) => {
      datosFinales[clave] = valor;
    });

    // Convertir el objeto a JSON
    const datosFinalesJSON = JSON.stringify(datosFinales, null, 2); // Indentado para hacerlo legible

    // Crear un Blob con el contenido JSON
    const blob = new Blob([datosFinalesJSON], { type: 'application/json' });
    
    // Crear una URL para el Blob
    const url = URL.createObjectURL(blob);

    // Crear un enlace de descarga
    const a = document.createElement('a');
    a.href = url;
    a.download = 'registro_datos.json'; // Nombre del archivo

    // Agregar el enlace al documento, hacer clic para descargar y luego eliminar el enlace
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);

    // Liberar la URL del objeto
    URL.revokeObjectURL(url);
  });
});
