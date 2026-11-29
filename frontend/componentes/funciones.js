document.addEventListener("DOMContentLoaded", function () {

  /* ⚠️ CONFIGURACIÓN DE RUTA DE TU BACKEND */

  const API_URL_EMPRESAS = 'http://localhost:3000/api/empresas';

  /* 2. VALIDAR DÍGITO DE VERIFICACIÓN DEL NIT */

  const inputNit = document.getElementById('numero_identificacion');
  const inputDv = document.getElementById('dv');
  const tipoIdentificacion = document.getElementById('tipo_identificacion');
  const mensajeErrorDv = document.getElementById('mensaje-error-dv');
  const pesosNit = [3, 7, 13, 17, 19, 23, 29, 37, 41, 43, 47, 53, 59, 67, 71];
  const fechaInicioFiscal = document.getElementById('fecha_inicio_fiscal');

  if (fechaInicioFiscal) {
    const hoy = new Date();
    hoy.setMinutes(hoy.getMinutes() - hoy.getTimezoneOffset());
    fechaInicioFiscal.max = hoy.toISOString().slice(0, 10);
  }

  if (inputNit && inputDv && tipoIdentificacion && mensajeErrorDv) {
    function mostrarErrorDv(mensaje) {
      mensajeErrorDv.textContent = mensaje;
      mensajeErrorDv.hidden = !mensaje;
      inputDv.setAttribute('aria-invalid', mensaje ? 'true' : 'false');
    }

    function calcularDigitoVerificacion(nit) {
      let suma = 0;

      for (let indice = 0; indice < nit.length; indice += 1) {
        const digito = Number(nit[nit.length - 1 - indice]);
        suma += digito * pesosNit[indice];
      }

      const residuo = suma % 11;
      return residuo <= 1 ? residuo : 11 - residuo;
    }

    function validarDigitoVerificacion() {
      inputNit.setCustomValidity('');
      inputDv.setCustomValidity('');
      inputNit.removeAttribute('aria-invalid');
      mostrarErrorDv('');

      const dv = inputDv.value.trim();
      if (!dv) return;

      if (!/^\d$/.test(dv)) {
        const mensaje = 'El DV debe ser un solo dígito entre 0 y 9.';
        inputDv.setCustomValidity(mensaje);
        mostrarErrorDv(mensaje);
        return;
      }

      if (tipoIdentificacion.value !== 'NIT') return;

      const nit = inputNit.value.trim();
      if (!/^\d{1,11}$/.test(nit)) {
        const mensaje = 'Ingresa un NIT de 1 a 11 dígitos para validar el DV.';
        inputNit.setCustomValidity(mensaje);
        inputNit.setAttribute('aria-invalid', 'true');
        inputDv.setCustomValidity(mensaje);
        mostrarErrorDv(mensaje);
        return;
      }

      const dvEsperado = calcularDigitoVerificacion(nit);
      if (Number(dv) !== dvEsperado) {
        const mensaje = 'El DV ingresado es incorrecto.';
        inputDv.setCustomValidity(mensaje);
        mostrarErrorDv(mensaje);
      }
    }

    inputNit.addEventListener('input', validarDigitoVerificacion);
    inputDv.addEventListener('input', validarDigitoVerificacion);
    tipoIdentificacion.addEventListener('change', validarDigitoVerificacion);
    validarDigitoVerificacion();
  }
  /* 3. CLASIFICACIÓN MIPYME EN TIEMPO REAL */
/* Rangos en pesos colombianos (COP) según decretos/tablas de Manufactura, Comercio y Servicios
 */
  const rangosMiPyME = {
    Manufactura: {
      microMax: 808000000,      // Hasta $808 Millones
      pequenaMax: 7025000000,   // Hasta $7.025 Millones
      medianaMax: 59512000000   // Hasta $59.512 Millones
    },
    Comercio: {
      microMax: 1534000000,     // Hasta $1.534 Millones
      pequenaMax: 14777000000,  // Hasta $14.777 Millones
      medianaMax: 74047000000   // Hasta $74.047 Millones
    },
    Servicios: {
      microMax: 1130000000,     // Hasta $1.130 Millones
      pequenaMax: 4522000000,   // Hasta $4.522 Millones
      medianaMax: 16554000000   // Hasta $16.554 Millones
    }
  };

  const selectSectorMiPyME = document.getElementById('sector_economico_mipyme');
  const inputResultadoMiPyME = document.getElementById('clasificacion_mipyme_resultado');
  const inputRangoMinimoMiPyME = document.getElementById('clasificacion_minimo_cop');
  const inputRangoMaximoMiPyME = document.getElementById('clasificacion_maximo_cop');
  const badgeTamanoMiPyME = document.getElementById('badge-tamano-mipyme');
  const detalleRangoMiPyME = document.getElementById('detalle-rango-mipyme');

  function agregarPuntoMiles(valor) {
    const valorLimpio = valor.replace(/\D/g, '');
    return valorLimpio.replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  }

  [inputRangoMinimoMiPyME, inputRangoMaximoMiPyME].forEach(input => {
    if (!input) return;

    input.addEventListener('input', function () {
      const posicion = this.selectionStart === null ? this.value.length : this.selectionStart;
      const digitosAntesDelCursor = this.value.slice(0, posicion).replace(/\D/g, '').length;
      this.value = agregarPuntoMiles(this.value);

      let nuevaPosicion = 0;
      let digitosContados = 0;
      while (nuevaPosicion < this.value.length && digitosContados < digitosAntesDelCursor) {
        if (/\d/.test(this.value[nuevaPosicion])) digitosContados += 1;
        nuevaPosicion += 1;
      }
      this.setSelectionRange(nuevaPosicion, nuevaPosicion);
    });
  });

  document.querySelectorAll('input[type="email"]').forEach(input => {
    input.value = input.value.toLowerCase();
    input.addEventListener('input', function () {
      this.value = this.value.toLowerCase();
    });
  });

  function formatoCOP(valor) {
    return new Intl.NumberFormat('es-CO', {
      style: 'currency',
      currency: 'COP',
      maximumFractionDigits: 0
    }).format(valor);
  }

  function calcularClasificacionMiPyME() {
    if (!selectSectorMiPyME || !inputResultadoMiPyME || !inputRangoMinimoMiPyME || !inputRangoMaximoMiPyME) return;

    const sector = selectSectorMiPyME.value;
    const tabla = rangosMiPyME[sector];

    if (!tabla) return;

    inputRangoMinimoMiPyME.setCustomValidity('');
    inputRangoMaximoMiPyME.setCustomValidity('');
    delete inputResultadoMiPyME.dataset.tamano;

    const minimo = inputRangoMinimoMiPyME.value === '' ? null : Number(inputRangoMinimoMiPyME.value.replace(/\./g, ''));
    const maximo = inputRangoMaximoMiPyME.value === '' ? null : Number(inputRangoMaximoMiPyME.value.replace(/\./g, ''));

    if (badgeTamanoMiPyME) {
      badgeTamanoMiPyME.textContent = 'Sin calcular';
    }

    if (minimo === null) {
      inputResultadoMiPyME.value = 'Ingresa los límites para calcular';
      if (detalleRangoMiPyME) {
        detalleRangoMiPyME.textContent = `Rangos de ${sector}: Micro ${formatoCOP(0)} a ${formatoCOP(tabla.microMax)}; Pequeña ${formatoCOP(tabla.microMax + 1)} a ${formatoCOP(tabla.pequenaMax)}; Mediana ${formatoCOP(tabla.pequenaMax + 1)} a ${formatoCOP(tabla.medianaMax)}.`;
      }
      return;
    }

    if (!Number.isSafeInteger(minimo) || minimo < 0) {
      inputRangoMinimoMiPyME.setCustomValidity('Ingresa un mínimo entero igual o mayor a cero.');
      inputResultadoMiPyME.value = 'Rango inválido';
      if (detalleRangoMiPyME) detalleRangoMiPyME.textContent = 'El mínimo debe ser un valor entero igual o mayor a cero.';
      return;
    }

    if (maximo !== null && (!Number.isSafeInteger(maximo) || maximo < minimo)) {
      inputRangoMaximoMiPyME.setCustomValidity('El máximo debe ser un entero igual o mayor que el mínimo.');
      inputResultadoMiPyME.value = 'Rango inválido';
      if (detalleRangoMiPyME) detalleRangoMiPyME.textContent = 'El máximo debe ser un valor entero igual o mayor que el mínimo.';
      return;
    }

    let tamano = '';
    let nombreTamano = '';
    if (maximo === null && minimo > tabla.medianaMax) {
      tamano = 'grande';
      nombreTamano = 'Gran empresa';
    } else if (maximo === null) {
      inputRangoMaximoMiPyME.setCustomValidity('Completa el máximo para clasificar el rango.');
      inputResultadoMiPyME.value = 'Completa el máximo del rango';
      if (detalleRangoMiPyME) detalleRangoMiPyME.textContent = `Solo Gran empresa puede dejar el máximo vacío (mínimo superior a ${formatoCOP(tabla.medianaMax)}).`;
      return;
    } else if (maximo <= tabla.microMax) {
      tamano = 'micro';
      nombreTamano = 'Microempresa';
    } else if (minimo >= tabla.microMax + 1 && maximo <= tabla.pequenaMax) {
      tamano = 'pequeña';
      nombreTamano = 'Pequeña empresa';
    } else if (minimo >= tabla.pequenaMax + 1 && maximo <= tabla.medianaMax) {
      tamano = 'mediana';
      nombreTamano = 'Mediana empresa';
    } else if (minimo > tabla.medianaMax) {
      tamano = 'grande';
      nombreTamano = 'Gran empresa';
    } else {
      inputRangoMaximoMiPyME.setCustomValidity('El rango debe estar dentro de una sola categoría MiPyME para el sector seleccionado.');
      inputResultadoMiPyME.value = 'Rango en más de una categoría';
      if (detalleRangoMiPyME) detalleRangoMiPyME.textContent = `El rango cruza los límites de clasificación de ${sector}. Ajusta los valores para que pertenezcan a una sola categoría.`;
      return;
    }

    inputResultadoMiPyME.value = `${nombreTamano} (${sector})`;
    inputResultadoMiPyME.dataset.tamano = tamano;
    if (badgeTamanoMiPyME) badgeTamanoMiPyME.textContent = nombreTamano;
    if (detalleRangoMiPyME) {
      detalleRangoMiPyME.textContent = maximo === null
        ? `Gran empresa en ${sector}: desde ${formatoCOP(minimo)}, sin límite máximo.`
        : `${nombreTamano} en ${sector}: ${formatoCOP(minimo)} a ${formatoCOP(maximo)}.`;
    }
  }

  if (selectSectorMiPyME && inputResultadoMiPyME && inputRangoMinimoMiPyME && inputRangoMaximoMiPyME) {
    selectSectorMiPyME.addEventListener('change', calcularClasificacionMiPyME);
    inputRangoMinimoMiPyME.addEventListener('input', calcularClasificacionMiPyME);
    inputRangoMaximoMiPyME.addEventListener('input', calcularClasificacionMiPyME);
    calcularClasificacionMiPyME();
  }

  const inputTotalDebitos = document.getElementById('total_debitos');
  const inputTotalCreditos = document.getElementById('total_creditos');
  const inputImagenBalance = document.getElementById('imagen_balance_general');
  const textoImagenBalance = document.getElementById('texto-imagen-balance');
  const mensajeErrorSaldos = document.getElementById('mensaje-error-saldos');
  const formularioHistorico = document.getElementById('form-historico-empresa');

  function validarSaldosIniciales(mostrarError) {
    if (!formularioHistorico || !inputTotalDebitos || !inputTotalCreditos || !inputImagenBalance || !mensajeErrorSaldos) return true;

    const archivoImagen = inputImagenBalance.files && inputImagenBalance.files[0];
    const hayDebitos = inputTotalDebitos.value !== '';
    const hayCreditos = inputTotalCreditos.value !== '';
    const ingresoManualCompleto = hayDebitos && hayCreditos;
    let mensaje = '';

    if (archivoImagen && archivoImagen.type && !['image/png', 'image/jpeg', 'image/webp'].includes(archivoImagen.type)) {
      mensaje = 'El archivo debe ser una imagen PNG, JPG o WEBP.';
    } else if (!archivoImagen && !ingresoManualCompleto) {
      mensaje = 'Adjunta una imagen del balance general o completa los totales de débitos y créditos.';
    }

    const mostrar = Boolean(mensaje) && (mostrarError || hayDebitos || hayCreditos || Boolean(archivoImagen));
    mensajeErrorSaldos.textContent = mostrar ? mensaje : '';
    mensajeErrorSaldos.hidden = !mostrar;
    inputTotalDebitos.setCustomValidity(!archivoImagen && hayCreditos && !hayDebitos ? 'Ingresa el total de débitos o adjunta una imagen.' : '');
    inputTotalCreditos.setCustomValidity(!archivoImagen && hayDebitos && !hayCreditos ? 'Ingresa el total de créditos o adjunta una imagen.' : '');
    return !mensaje;
  }

  if (formularioHistorico && inputTotalDebitos && inputTotalCreditos && inputImagenBalance && textoImagenBalance) {
    [inputTotalDebitos, inputTotalCreditos].forEach(input => {
      input.addEventListener('input', () => validarSaldosIniciales(false));
    });

    inputImagenBalance.addEventListener('change', function () {
      const archivoImagen = this.files && this.files[0];
      textoImagenBalance.textContent = archivoImagen
        ? `Imagen seleccionada: ${archivoImagen.name}`
        : 'Haz clic aquí para seleccionar una imagen (PNG, JPG o WEBP)';
      validarSaldosIniciales(false);
    });
  }

  function leerArchivoComoDataUrl(archivo) {
    return new Promise((resolve, reject) => {
      const lector = new FileReader();
      lector.onload = () => {
        if (typeof lector.result === 'string') {
          resolve(lector.result);
        } else {
          reject(new Error('No se pudo leer el archivo seleccionado.'));
        }
      };
      lector.onerror = () => reject(lector.error || new Error('No se pudo leer el archivo seleccionado.'));
      lector.readAsDataURL(archivo);
    });
  }
  /* 4. LISTAR EMPRESAS DESDE EL BACKEND (PANEL) */
const contenedorEmpresas = document.getElementById('contenedor-empresas');
  const buscadorEmpresas = document.getElementById('buscador-empresas');
  let listaEmpresasGlobal = [];

  function renderizarTarjetas(empresas) {
    if (!contenedorEmpresas) return;
    contenedorEmpresas.innerHTML = '';

    if (empresas.length === 0) {
      contenedorEmpresas.innerHTML = `
        <div id="role__tarjetas__estado-lista-empresas" style="text-align: center; color: var(--azul-pizarra); padding: 2rem;">
          No hay empresas registradas o no coinciden con la búsqueda.
        </div>`;
      return;
    }

    const coloresAvatar = ['#011E31', '#0C4160', '#56A396'];

    empresas.forEach((emp, index) => {
      const nombre = emp.razon_social || emp.nombre_comercial || emp.nombre || 'Empresa Sin Nombre';
      const nit = emp.numero_identificacion || emp.nit || 'Sin NIT';
      const dv = (emp.dv !== undefined && emp.dv !== null && emp.dv !== '')
        ? `-${emp.dv}`
        : (emp.digito_verificacion !== undefined && emp.digito_verificacion !== null ? `-${emp.digito_verificacion}` : '');
      const ciudad = emp.ciudad || 'Colombia';
      
      const estadoDato = emp.activo !== undefined && emp.activo !== null
        ? emp.activo
        : emp.estado;
      const valorEstado = typeof estadoDato === 'string'
        ? estadoDato.trim().toLowerCase()
        : estadoDato;
      const empresaActiva = ![false, 0, 'false', '0', 'inactivo', 'inactiva', 'no'].includes(valorEstado);
      const textoEstado = empresaActiva ? 'Activo' : 'Inactivo';
      const claseEstado = empresaActiva
        ? 'estado-empresa-activa'
        : 'estado-empresa-inactiva';

      

      const iniciales = nombre.trim().substring(0, 2).toUpperCase();
      const colorFondo = coloresAvatar[index % coloresAvatar.length];

      const tarjeta = document.createElement('div');
      tarjeta.id = `role__tarjetas__tarjeta-empresa-item__${index}`;
      tarjeta.innerHTML = `
        <div id="info-empresa-${index}">
          <div id="avatar-empresa-${index}" style="background-color: ${colorFondo};">${iniciales}</div>
          <div>
            <h3 id="nombre-empresa-${index}">${nombre} <span class="etiqueta-obligacion ${claseEstado}">${textoEstado}</span></h3>
            <p id="detalles-empresa-${index}">NIT ${nit}${dv} • ${ciudad}</p>
          </div>
        </div>
        <div id="icono-flecha-${index}">&rsaquo;</div>
      `;

      tarjeta.addEventListener('click', () => {
        const identificador = emp.id || emp.nit || emp.numero_identificacion;
        if (identificador) {
          sessionStorage.setItem('id_empresa_activa', identificador);
          window.location.href = `dashboard_empresa.html?id=${encodeURIComponent(identificador)}`;
        }
      });

      contenedorEmpresas.appendChild(tarjeta);
    });
  }

  async function cargarEmpresasDesdeBackend() {
    if (!contenedorEmpresas) return;

    try {
      const respuesta = await fetch(API_URL_EMPRESAS);
      if (!respuesta.ok) throw new Error('Error al consultar el servidor');

      const datos = await respuesta.json();
      listaEmpresasGlobal = Array.isArray(datos) ? datos : (datos.data || datos.empresas || []);
      renderizarTarjetas(listaEmpresasGlobal);
    } catch (error) {
      console.error('Error cargando empresas:', error);
      contenedorEmpresas.innerHTML = `
        <div id="role__tarjetas__error-lista-empresas" style="text-align: center; color: #b91c1c; padding: 2rem;">
          No se pudo conectar con el servidor para cargar las empresas. Verifica que el backend esté encendido.
        </div>`;
    }
  }

  if (contenedorEmpresas) {
    cargarEmpresasDesdeBackend();

    if (buscadorEmpresas) {
      buscadorEmpresas.addEventListener('input', function (e) {
        const texto = e.target.value.toLowerCase().trim();
        const filtradas = listaEmpresasGlobal.filter(emp => {
          const nombre = (emp.razon_social || emp.nombre_comercial || emp.nombre || '').toLowerCase();
          const nit = String(emp.numero_identificacion || emp.nit || '').toLowerCase();
          return nombre.includes(texto) || nit.includes(texto);
        });
        renderizarTarjetas(filtradas);
      });
    }
  }
  /* 5. ENVIAR NUEVA EMPRESA AL BACKEND (POST) */
const formularioEmpresa = document.querySelector('form');
  if (formularioEmpresa && !document.getElementById('form-informacion-empresa')) {
    formularioEmpresa.addEventListener('submit', async function (e) {
      e.preventDefault();

      const formularioActual = e.currentTarget;
      if (formularioActual === formularioHistorico && !validarSaldosIniciales(true)) {
        formularioActual.reportValidity();
        return;
      }

      if (!formularioActual.checkValidity()) {
        formularioActual.reportValidity();
        return;
      }

      try {
        const archivoImagenBalance = inputImagenBalance && inputImagenBalance.files
          ? inputImagenBalance.files[0]
          : null;
        const valorMinimoMiPyME = inputRangoMinimoMiPyME && inputRangoMinimoMiPyME.value !== ''
          ? Number(inputRangoMinimoMiPyME.value.replace(/\./g, ''))
          : null;
        const valorMaximoMiPyME = inputRangoMaximoMiPyME && inputRangoMaximoMiPyME.value !== ''
          ? Number(inputRangoMaximoMiPyME.value.replace(/\./g, ''))
          : null;
        const fechaApertura = document.getElementById('fecha_inicio_fiscal')?.value || null;

        const datosNuevaEmpresa = {
          activo: document.getElementById('activo')
            ? document.getElementById('activo').value === 'true'
            : true,
          razon_social: document.getElementById('razon_social')?.value || '',
          nombre_comercial: document.getElementById('nombre_comercial')?.value || '',
          tipo_identificacion: document.getElementById('tipo_identificacion')?.value || 'NIT',
          pais: document.getElementById('pais')?.value || 'Colombia',
          numero_identificacion: document.getElementById('numero_identificacion')?.value || '',
          dv: document.getElementById('dv')?.value || '',
          departamento: document.getElementById('departamento')?.value || '',
          ciudad: document.getElementById('ciudad')?.value || '',
          direccion: document.getElementById('direccion')?.value || '',
          telefono: document.getElementById('telefono')?.value || '',
          correo_electronico: document.getElementById('correo_electronico')?.value || '',
          fecha_inicio_fiscal: fechaApertura,
          fecha_apertura: fechaApertura,
          codigo_actividad_economica: document.getElementById('codigo_actividad_economica')?.value || '',
          regimen_fiscal: document.getElementById('regimen_fiscal')?.value || '',
          sector_economico_mipyme: selectSectorMiPyME?.value || '',
          clasificacion_mipyme: inputResultadoMiPyME?.dataset.tamano || '',
          clasificacion_minimo_cop: valorMinimoMiPyME,
          clasificacion_maximo_cop: valorMaximoMiPyME,
          total_debitos: inputTotalDebitos && inputTotalDebitos.value !== '' ? Number(inputTotalDebitos.value) : null,
          total_creditos: inputTotalCreditos && inputTotalCreditos.value !== '' ? Number(inputTotalCreditos.value) : null,
          imagen_balance_general: archivoImagenBalance ? await leerArchivoComoDataUrl(archivoImagenBalance) : null,
          nombre_representante: document.getElementById('nombre_representante')?.value || '',
          documento_representante: document.getElementById('documento_representante')?.value || ''
        };

        const respuesta = await fetch(API_URL_EMPRESAS, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(datosNuevaEmpresa)
        });

        if (respuesta.ok) {
          window.location.href = 'dashboard_principal.html';
        } else {
          const errorInfo = await respuesta.json().catch(() => ({}));
          alert('No se pudo guardar la empresa: ' + (errorInfo.message || 'Error en el servidor'));
        }
      } catch (error) {
        console.error('Error al enviar formulario:', error);
        alert('Error de conexión con el servidor al intentar crear la empresa.');
      }
    });
  }
  /* 6. SELECTOR DE DEPARTAMENTOS Y CIUDADES */
  const colombiaData = window.CIUDADES_POR_DEPARTAMENTO;
  const selectDepartamento = document.getElementById('departamento');
  const selectCiudad = document.getElementById('ciudad');

  if (selectDepartamento && selectCiudad && colombiaData) {
    Object.keys(colombiaData).sort().forEach(depto => {
      const option = document.createElement('option');
      option.value = depto;
      option.textContent = depto;
      selectDepartamento.appendChild(option);
    });

    const departamentoInicial = selectDepartamento.dataset.valorInicial;
    const ciudadInicial = selectCiudad.dataset.valorInicial;
    if (departamentoInicial && colombiaData[departamentoInicial]) {
      selectDepartamento.value = departamentoInicial;
      colombiaData[departamentoInicial].sort().forEach(ciudad => {
        const option = document.createElement('option');
        option.value = ciudad;
        option.textContent = ciudad;
        selectCiudad.appendChild(option);
      });
      selectCiudad.value = ciudadInicial || '';
      selectCiudad.disabled = false;
    }

    selectDepartamento.addEventListener('change', function () {
      const deptoSeleccionado = this.value;
      selectCiudad.innerHTML = '<option value="" disabled selected>Selecciona una ciudad...</option>';

      if (deptoSeleccionado && colombiaData[deptoSeleccionado]) {
        selectCiudad.disabled = false;
        colombiaData[deptoSeleccionado].sort().forEach(ciudad => {
          const option = document.createElement('option');
          option.value = ciudad;
          option.textContent = ciudad;
          selectCiudad.appendChild(option);
        });
      } else {
        selectCiudad.disabled = true;
      }
    });
  }
  /* 7. BUSCADOR AUTOCOMPLETE CÓDIGOS CIIU */
const codigosCIIU = [
    { codigo: "0113", desc: "Cultivo de hortalizas, raíces y tubérculos" },
    { codigo: "0123", desc: "Cultivo de café" },
    { codigo: "0141", desc: "Cría de ganado bovino y bufalino" },
    { codigo: "1081", desc: "Elaboración de productos de panadería" },
    { codigo: "1410", desc: "Confección de prendas de vestir, excepto prendas de piel" },
    { codigo: "2511", desc: "Fabricación de productos metálicos para uso estructural" },
    { codigo: "4111", desc: "Construcción de edificios residenciales" },
    { codigo: "4520", desc: "Mantenimiento y reparación de vehículos automotores" },
    { codigo: "4631", desc: "Comercio al por mayor de productos alimenticios" },
    { codigo: "4711", desc: "Comercio al por menor en establecimientos no especializados" },
    { codigo: "4771", desc: "Comercio al por menor de prendas de vestir y sus accesorios" },
    { codigo: "4773", desc: "Comercio al por menor de productos farmacéuticos y medicinales" },
    { codigo: "4791", desc: "Comercio al por menor realizado a través de Internet" },
    { codigo: "5611", desc: "Expendio a la mesa de comidas preparadas (restaurantes)" },
    { codigo: "6201", desc: "Actividades de desarrollo de sistemas informáticos (software)" },
    { codigo: "6202", desc: "Actividades de consultoría informática" },
    { codigo: "6810", desc: "Actividades inmobiliarias" },
    { codigo: "6920", desc: "Actividades de contabilidad, teneduría de libros y auditoría" },
    { codigo: "7020", desc: "Actividades de consultoría de gestión" },
    { codigo: "7310", desc: "Publicidad y marketing" },
    { codigo: "8299", desc: "Otras actividades de servicio de apoyo a las empresas" }
  ];

  const inputCIIU = document.getElementById('codigo_actividad_economica');
  if (inputCIIU) {
    const contenedorAutocomplete = inputCIIU.parentElement;
    contenedorAutocomplete.id += '__contenedor-autocomplete__';

    let listaSugerencias = document.getElementById('lista-sugerencias-ciiu');
    if (!listaSugerencias) {
      listaSugerencias = document.createElement('div');
      listaSugerencias.id = 'lista-sugerencias-ciiu';
      contenedorAutocomplete.appendChild(listaSugerencias);
    }

    function renderizarSugerencias(filtro = '') {
      listaSugerencias.innerHTML = '';
      const textoBusqueda = filtro.toLowerCase().trim();

      const filtrados = codigosCIIU.filter(item =>
        item.codigo.includes(textoBusqueda) ||
        item.desc.toLowerCase().includes(textoBusqueda)
      );

      if (filtrados.length === 0) {
        const divVacio = document.createElement('div');
        divVacio.id = 'lista-sugerencias-sin-resultados';
        divVacio.textContent = 'No se encontraron códigos con ese criterio';
        listaSugerencias.appendChild(divVacio);
      } else {
        filtrados.forEach(item => {
          const divItem = document.createElement('div');
          divItem.id = `opcion-ciiu-${item.codigo}`;
          divItem.innerHTML = `<span id="codigo-ciiu-${item.codigo}">${item.codigo}</span> - ${item.desc}`;

          divItem.addEventListener('mousedown', (e) => {
            e.preventDefault();
            inputCIIU.value = `${item.codigo} - ${item.desc}`;
            listaSugerencias.innerHTML = '';
            listaSugerencias.id = 'lista-sugerencias-ciiu';
          });

          listaSugerencias.appendChild(divItem);
        });
      }
      listaSugerencias.id = 'lista-sugerencias-ciiu-activa';
    }

    inputCIIU.addEventListener('focus', () => renderizarSugerencias(inputCIIU.value));
    inputCIIU.addEventListener('input', () => renderizarSugerencias(inputCIIU.value));

    inputCIIU.addEventListener('blur', () => {
      setTimeout(() => {
        listaSugerencias.id = 'lista-sugerencias-ciiu';
      }, 200);
    });
  }
});


/* ----------------------- EDITAR EMPRESA ----------------------- */

// Solo corre en la página de información (si no hay formulario, no hace nada)
document.addEventListener("DOMContentLoaded", function () {
    const formulario = document.getElementById("form-informacion-empresa");
    if (!formulario) return;

    const botonEditar = document.getElementById("btn-editar-empresa");
    const botonCancelar = document.getElementById("btn-cancelar-edicion");
    const nota = document.getElementById("nota-formulario");
    const textoNota = nota.textContent;
    const campos = formulario.querySelectorAll("input, select");
    let valoresOriginales = {};

    // Bloquea o desbloquea todos los campos
    function bloquearCampos(bloquear) {
        campos.forEach(function (campo) {
            if (campo.tagName === "SELECT" || campo.type === "file") {
                campo.disabled = bloquear;
            } else if (campo.dataset.calculado === "true") {
                campo.readOnly = true;
            } else {
                campo.readOnly = bloquear;
            }
        });
        formulario.classList.toggle("modo-edicion", !bloquear);
    }

    function iniciarEdicion() {
        valoresOriginales = {};
        campos.forEach(function (campo) {
            if (campo.type !== "file") valoresOriginales[campo.id] = campo.value;
        });
        bloquearCampos(false);
        botonEditar.textContent = "Guardar cambios";
        botonCancelar.hidden = false;
        nota.textContent = "Estás editando la información de la empresa.";
        document.getElementById("razon_social").focus();
    }

    function terminarEdicion() {
        bloquearCampos(true);
        botonEditar.textContent = "Editar empresa";
        botonCancelar.hidden = true;
    }

    // Al cargar, todo bloqueado
    bloquearCampos(true);

    // El botón es type="submit": se intercepta para que no recargue ni cambie de página
    formulario.addEventListener("submit", function (evento) {
        evento.preventDefault();

        // Primer clic: pasa a modo edición
        if (!formulario.classList.contains("modo-edicion")) {
            iniciarEdicion();
            return;
        }

        // Segundo clic: valida y guarda
        if (!formulario.reportValidity()) return;

        // Actualiza el nombre de la tarjeta superior
        document.querySelector("#tarjeta-info-principal h2").textContent =
            document.getElementById("razon_social").value;

        terminarEdicion();
        nota.textContent = "Cambios guardados.";
        setTimeout(function () { nota.textContent = textoNota; }, 3000);

        // Aquí iría el envío al servidor (fetch) cuando exista el backend
    });

    // Cancelar: restaura lo que había antes de editar
    botonCancelar.addEventListener("click", function () {
        campos.forEach(function (campo) {
            if (campo.type === "file") {
                campo.value = "";
            } else if (campo.id !== "departamento" && campo.id !== "ciudad" && campo.id in valoresOriginales) {
                campo.value = valoresOriginales[campo.id];
            }
        });

        const selectDepartamento = document.getElementById("departamento");
        const selectCiudad = document.getElementById("ciudad");
        if (selectDepartamento && selectCiudad) {
            selectDepartamento.value = valoresOriginales.departamento || "";
            selectDepartamento.dispatchEvent(new Event("change", { bubbles: true }));
            selectCiudad.value = valoresOriginales.ciudad || "";
        }

        ["numero_identificacion", "dv", "clasificacion_minimo_cop", "clasificacion_maximo_cop"].forEach(function (id) {
            const campo = document.getElementById(id);
            if (campo) campo.dispatchEvent(new Event("input", { bubbles: true }));
        });
        const tipoIdentificacion = document.getElementById("tipo_identificacion");
        if (tipoIdentificacion) tipoIdentificacion.dispatchEvent(new Event("change", { bubbles: true }));

        if (textoImagenBalance) {
            textoImagenBalance.textContent = "Haz clic aquí para seleccionar una imagen (PNG, JPG o WEBP)";
        }
        terminarEdicion();
        nota.textContent = textoNota;
    });

    /* ----------------------- ARTICULOS ----------------------- */

    (() => {
    'use strict';

    const ARTICULOS_DEMO = [
        {
            id: 'pos-104',
            codigo: 'POS-104',
            nombre: 'Impresora térmica POS',
            descripcion: 'Impresora térmica de 80 mm con conexión USB y Ethernet.',
            tipo: 'Producto',
            subcuenta: '143505',
            costo: 495000,
            precio: 680000,
            aplicaDescuento: true,
            descuento: 5,
            total: 646000,
            estado: 'Activo'
        },
        {
            id: 'lec-220',
            codigo: 'LEC-220',
            nombre: 'Lector de código de barras',
            descripcion: 'Lector de código de barras para punto de venta.',
            tipo: 'Producto',
            subcuenta: '143505',
            costo: 220000,
            precio: 315000,
            aplicaDescuento: false,
            descuento: 0,
            total: 315000,
            estado: 'Activo'
        },
        {
            id: 'ser-015',
            codigo: 'SER-015',
            nombre: 'Instalación y configuración',
            descripcion: 'Instalación y configuración inicial del equipo.',
            tipo: 'Servicio',
            subcuenta: '513550',
            costo: 90000,
            precio: 180000,
            aplicaDescuento: false,
            descuento: 0,
            total: 180000,
            estado: 'Activo'
        },
        {
            id: 'ins-080',
            codigo: 'INS-080',
            nombre: 'Rollo térmico 80 mm x 10',
            descripcion: 'Paquete de diez rollos térmicos de 80 mm.',
            tipo: 'Producto',
            subcuenta: '143505',
            costo: 58000,
            precio: 92000,
            aplicaDescuento: false,
            descuento: 0,
            total: 92000,
            estado: 'Inactivo'
        }
    ];

    const moneda = new Intl.NumberFormat('es-CO', {
        maximumFractionDigits: 2
    });

    function mostrarMensaje(mensaje, tipo) {
        const elemento = document.getElementById('mensaje-articulos');
        if (!elemento) {
            console.error(mensaje);
            return;
        }

        elemento.textContent = mensaje;
        elemento.dataset.tipo = tipo || 'info';
        elemento.hidden = !mensaje;
    }

    function obtenerClaveAlmacenamiento() {
        try {
            const empresaId = sessionStorage.getItem('id_empresa_activa') || 'sin-empresa';
            return `articulos_empresa_${empresaId}`;
        } catch (error) {
            console.error('No se pudo acceder al almacenamiento de sesión.', error);
            mostrarMensaje('El navegador no permitió acceder al almacenamiento de artículos.', 'error');
            return null;
        }
    }

    const claveAlmacenamiento = obtenerClaveAlmacenamiento();

    function esArticuloValido(articulo) {
        return articulo &&
            typeof articulo.id === 'string' &&
            typeof articulo.codigo === 'string' &&
            typeof articulo.nombre === 'string' &&
            typeof articulo.descripcion === 'string' &&
            (articulo.tipo === 'Producto' || articulo.tipo === 'Servicio') &&
            typeof articulo.subcuenta === 'string' &&
            Number.isFinite(articulo.costo) &&
            Number.isFinite(articulo.precio) &&
            typeof articulo.aplicaDescuento === 'boolean' &&
            Number.isFinite(articulo.descuento) &&
            Number.isFinite(articulo.total) &&
            (articulo.estado === 'Activo' || articulo.estado === 'Inactivo');
    }

    function cargarArticulos() {
        if (!claveAlmacenamiento) {
            return null;
        }

        try {
            const datos = sessionStorage.getItem(claveAlmacenamiento);
            if (datos === null) {
                const articulosIniciales = ARTICULOS_DEMO.map((articulo) => ({ ...articulo }));
                sessionStorage.setItem(claveAlmacenamiento, JSON.stringify(articulosIniciales));
                return articulosIniciales;
            }

            const articulos = JSON.parse(datos);
            if (!Array.isArray(articulos) || !articulos.every(esArticuloValido)) {
                throw new Error('Los datos de artículos no tienen un formato válido.');
            }
            return articulos;
        } catch (error) {
            console.error('No se pudieron cargar los artículos de esta sesión.', error);
            mostrarMensaje('No se pudieron cargar los artículos. Recarga la página e inténtalo de nuevo.', 'error');
            return null;
        }
    }

    function guardarArticulos(articulos) {
        if (!claveAlmacenamiento) {
            return false;
        }

        try {
            sessionStorage.setItem(claveAlmacenamiento, JSON.stringify(articulos));
            return true;
        } catch (error) {
            console.error('No se pudieron guardar los artículos de esta sesión.', error);
            mostrarMensaje('No se pudieron guardar los cambios.', 'error');
            return false;
        }
    }

    function formatearMoneda(valor) {
        return `$ ${moneda.format(valor)}`;
    }

    function convertirMonto(valor) {
        const entrada = String(valor).trim().replace(/\$/g, '').replace(/\s/g, '');
        if (!entrada) {
            return null;
        }

        let normalizado = entrada;
        if (normalizado.includes(',') && normalizado.includes('.')) {
            normalizado = normalizado.replace(/\./g, '').replace(',', '.');
        } else if (normalizado.includes(',')) {
            normalizado = normalizado.replace(',', '.');
        } else if (/^\d{1,3}(\.\d{3})+$/.test(normalizado)) {
            normalizado = normalizado.replace(/\./g, '');
        }

        if (!/^\d+(\.\d{1,2})?$/.test(normalizado)) {
            return NaN;
        }

        const monto = Number(normalizado);
        return Number.isFinite(monto) ? monto : NaN;
    }

    function normalizarTexto(texto) {
        return texto.trim().toLocaleLowerCase('es').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    }

    function leerOpcionSeleccionada(grupo) {
        const boton = grupo.querySelector('button[aria-pressed="true"]');
        return boton ? boton.textContent.trim() : '';
    }

    function seleccionarOpcion(grupo, valor) {
        const valorNormalizado = normalizarTexto(valor);
        grupo.querySelectorAll('button').forEach((boton) => {
            const seleccionado = normalizarTexto(boton.textContent) === valorNormalizado;
            boton.setAttribute('aria-pressed', String(seleccionado));
        });
    }

    function configurarSelectorOpciones() {
        document.querySelectorAll('[data-options]').forEach((grupo) => {
            grupo.addEventListener('click', (evento) => {
                const boton = evento.target.closest('button');
                if (!boton || !grupo.contains(boton)) {
                    return;
                }

                grupo.querySelectorAll('button').forEach((opcion) => {
                    opcion.setAttribute('aria-pressed', String(opcion === boton));
                });

                if (grupo.id === 'opciones-descuento-articulo') {
                    actualizarCampoDescuento();
                    actualizarTotal();
                }
            });
        });
    }

    function actualizarCampoDescuento() {
        const grupo = document.getElementById('opciones-descuento-articulo');
        const campo = document.getElementById('porcentaje-descuento');
        if (!grupo || !campo) {
            return;
        }

        const aplicaDescuento = normalizarTexto(leerOpcionSeleccionada(grupo)) === 'si';
        campo.disabled = !aplicaDescuento;
        if (!aplicaDescuento) {
            campo.value = '0';
        }
    }

    function actualizarTotal() {
        const precio = document.getElementById('precio-articulo');
        const porcentaje = document.getElementById('porcentaje-descuento');
        const total = document.getElementById('total-articulo');
        const grupoDescuento = document.getElementById('opciones-descuento-articulo');
        if (!precio || !porcentaje || !total || !grupoDescuento) {
            return;
        }

        const precioNumerico = convertirMonto(precio.value);
        const descuentoActivo = normalizarTexto(leerOpcionSeleccionada(grupoDescuento)) === 'si';
        const porcentajeNumerico = descuentoActivo
            ? (porcentaje.value.trim() ? Number(porcentaje.value) : NaN)
            : 0;
        if (precioNumerico === null || Number.isNaN(precioNumerico) ||
            !Number.isFinite(porcentajeNumerico) || porcentajeNumerico < 0 || porcentajeNumerico > 100) {
            total.value = '';
            return;
        }

        const valorFinal = precioNumerico * (1 - porcentajeNumerico / 100);
        total.value = formatearMoneda(Math.round(valorFinal * 100) / 100);
    }

    function configurarCalculoFormulario() {
        const formulario = document.getElementById('formulario-articulo');
        if (!formulario) {
            return;
        }

        const precio = document.getElementById('precio-articulo');
        const costo = document.getElementById('costo-articulo');
        const porcentaje = document.getElementById('porcentaje-descuento');

        [precio, costo].forEach((campo) => {
            campo.addEventListener('input', actualizarTotal);
            campo.addEventListener('blur', () => {
                const monto = convertirMonto(campo.value);
                if (monto !== null && Number.isFinite(monto)) {
                    campo.value = formatearMoneda(monto);
                }
            });
        });
        porcentaje.addEventListener('input', actualizarTotal);
        configurarSelectorOpciones();
    }

    function crearArticuloDesdeFormulario() {
        const grupoTipo = document.getElementById('opciones-tipo-articulo');
        const grupoDescuento = document.getElementById('opciones-descuento-articulo');
        const grupoEstado = document.getElementById('botones-selector');
        const costo = convertirMonto(document.getElementById('costo-articulo').value);
        const precio = convertirMonto(document.getElementById('precio-articulo').value);
        const aplicaDescuento = normalizarTexto(leerOpcionSeleccionada(grupoDescuento)) === 'si';
        const porcentaje = document.getElementById('porcentaje-descuento').value.trim();
        const descuento = aplicaDescuento ? (porcentaje ? Number(porcentaje) : NaN) : 0;
        const codigo = document.getElementById('codigo-articulo').value.trim();
        const nombre = document.getElementById('nombre-articulo').value.trim();

        if (!codigo || !nombre) {
            mostrarMensaje('Ingresa el código y el nombre del artículo.', 'error');
            return null;
        }
        if (costo === null || precio === null || !Number.isFinite(costo) || !Number.isFinite(precio)) {
            mostrarMensaje('Ingresa valores válidos para el costo y el precio de venta.', 'error');
            return null;
        }
        if (costo < 0 || precio < 0 || !Number.isFinite(descuento) || descuento < 0 || descuento > 100) {
            mostrarMensaje('El costo, el precio y el descuento deben estar dentro de los valores permitidos.', 'error');
            return null;
        }

        const valorFinal = precio * (1 - descuento / 100);
        return {
            codigo,
            nombre,
            descripcion: document.getElementById('descripcion-articulo').value.trim(),
            tipo: leerOpcionSeleccionada(grupoTipo),
            subcuenta: document.getElementById('subcuenta-articulo').value.trim(),
            costo,
            precio,
            aplicaDescuento,
            descuento,
            total: Math.round(valorFinal * 100) / 100,
            estado: leerOpcionSeleccionada(grupoEstado)
        };
    }

    function configurarFormulario(articulos) {
        const formulario = document.getElementById('formulario-articulo');
        if (!formulario) {
            return;
        }

        configurarCalculoFormulario();
        const parametros = new URLSearchParams(window.location.search);
        const idEdicion = parametros.get('id');
        const articuloExistente = idEdicion
            ? articulos.find((articulo) => articulo.id === idEdicion)
            : null;

        if (idEdicion && !articuloExistente) {
            mostrarMensaje('No se encontró el artículo que intentas editar en esta sesión.', 'error');
            formulario.querySelector('[type="submit"]').disabled = true;
            return;
        }

        if (articuloExistente) {
            document.title = 'Editar Artículo - Mi Caja PLUS';
            document.querySelector('#barra-superior h1').textContent = 'Editar artículo';
            document.querySelector('#encabezado-pagina > span').textContent = 'EDICIÓN DE REGISTRO';
            document.getElementById('codigo-articulo').value = articuloExistente.codigo;
            document.getElementById('nombre-articulo').value = articuloExistente.nombre;
            document.getElementById('descripcion-articulo').value = articuloExistente.descripcion;
            document.getElementById('subcuenta-articulo').value = articuloExistente.subcuenta;
            document.getElementById('costo-articulo').value = formatearMoneda(articuloExistente.costo);
            document.getElementById('precio-articulo').value = formatearMoneda(articuloExistente.precio);
            document.getElementById('porcentaje-descuento').value = String(articuloExistente.descuento);
            seleccionarOpcion(document.getElementById('opciones-tipo-articulo'), articuloExistente.tipo);
            seleccionarOpcion(
                document.getElementById('opciones-descuento-articulo'),
                articuloExistente.aplicaDescuento ? 'Sí' : 'No'
            );
            seleccionarOpcion(document.getElementById('botones-selector'), articuloExistente.estado);
            actualizarCampoDescuento();
            formulario.querySelector('[type="submit"]').textContent = 'Guardar cambios';
            document.getElementById('total-articulo').value = formatearMoneda(articuloExistente.total);
        } else {
            actualizarCampoDescuento();
        }

        formulario.addEventListener('submit', (evento) => {
            evento.preventDefault();
            mostrarMensaje('', 'info');
            if (!formulario.reportValidity()) {
                return;
            }

            const datos = crearArticuloDesdeFormulario();
            if (!datos) {
                return;
            }

            const codigoDuplicado = articulos.some((articulo) =>
                normalizarTexto(articulo.codigo) === normalizarTexto(datos.codigo) &&
                articulo.id !== idEdicion
            );
            if (codigoDuplicado) {
                mostrarMensaje('Ya existe un artículo con ese código. Usa un código diferente.', 'error');
                document.getElementById('codigo-articulo').focus();
                return;
            }

            if (idEdicion) {
                const indice = articulos.findIndex((articulo) => articulo.id === idEdicion);
                articulos[indice] = { ...articulos[indice], ...datos };
            } else {
                datos.id = `art-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
                articulos.push(datos);
            }

            if (guardarArticulos(articulos)) {
                window.location.href = 'servicios_producto.html';
            }
        });

        document.getElementById('cancelar-articulo').addEventListener('click', () => {
            window.location.href = 'servicios_producto.html';
        });
    }

    function crearElemento(tag, texto, clase) {
        const elemento = document.createElement(tag);
        if (texto !== undefined) {
            elemento.textContent = texto;
        }
        if (clase) {
            elemento.className = clase;
        }
        return elemento;
    }

    function configurarListado(articulos) {
        const lista = document.getElementById('lista-articulos');
        if (!lista) {
            return;
        }

        const busqueda = document.getElementById('buscar-articulos');
        const contador = document.getElementById('contador-articulos');
        const filtros = {
            tipo: 'Todos',
            estado: 'Todos'
        };

        function renderizar() {
            const consulta = normalizarTexto(busqueda.value);
            const visibles = articulos.filter((articulo) => {
                const coincideConsulta = normalizarTexto(`${articulo.nombre} ${articulo.codigo}`).includes(consulta);
                const coincideTipo = filtros.tipo === 'Todos' || articulo.tipo === filtros.tipo;
                const coincideEstado = filtros.estado === 'Todos' || articulo.estado === filtros.estado;
                return coincideConsulta && coincideTipo && coincideEstado;
            });

            lista.replaceChildren();
            visibles.forEach((articulo) => {
                const tarjeta = crearElemento('article');
                tarjeta.tabIndex = 0;
                tarjeta.setAttribute('role', 'link');
                tarjeta.setAttribute('aria-label', `Ver detalle de ${articulo.nombre}`);
                tarjeta.dataset.articuloId = articulo.id;

                const informacion = crearElemento('div');
                const tituloEstado = crearElemento('div');
                tituloEstado.append(
                    crearElemento('h4', articulo.nombre),
                    crearElemento('span', articulo.estado)
                );
                tituloEstado.lastElementChild.dataset.status = articulo.estado;
                informacion.append(
                    tituloEstado,
                    crearElemento('p', `${articulo.codigo} · ${articulo.tipo}`)
                );

                const precio = crearElemento('span', formatearMoneda(articulo.precio));
                const icono = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
                icono.setAttribute('viewBox', '0 0 24 24');
                icono.setAttribute('aria-hidden', 'true');
                const trazo = document.createElementNS('http://www.w3.org/2000/svg', 'path');
                trazo.setAttribute('d', 'M9.62012 18.25L15.8701 12L9.62012 5.75');
                trazo.setAttribute('stroke', '#323544');
                trazo.setAttribute('stroke-width', '1.5');
                trazo.setAttribute('stroke-linecap', 'round');
                trazo.setAttribute('stroke-linejoin', 'round');
                icono.append(trazo);
                tarjeta.append(informacion, precio, icono);
                lista.append(tarjeta);
            });

            if (!visibles.length) {
                lista.append(crearElemento('p', 'No se encontraron artículos con esos criterios.', 'sin-resultados-articulos'));
            }
            contador.textContent = `${visibles.length} ${visibles.length === 1 ? 'registro' : 'registros'}`;
        }

        function configurarGrupoFiltro(id, atributo, clave) {
            const grupo = document.getElementById(id);
            grupo.querySelectorAll('button').forEach((boton) => {
                boton.addEventListener('click', () => {
                    filtros[clave] = boton.dataset[atributo];
                    grupo.querySelectorAll('button').forEach((opcion) => {
                        const activo = opcion === boton;
                        opcion.classList.toggle('activo', activo);
                        opcion.setAttribute('aria-pressed', String(activo));
                    });
                    renderizar();
                });
            });
        }

        busqueda.addEventListener('input', renderizar);
        configurarGrupoFiltro('filtro-tipo-articulo', 'tipoFilter', 'tipo');
        configurarGrupoFiltro('filtro-estado-articulo', 'estadoFilter', 'estado');
        lista.addEventListener('click', (evento) => {
            const tarjeta = evento.target.closest('[data-articulo-id]');
            if (tarjeta) {
                window.location.href = `detalle_produc_servi.html?id=${encodeURIComponent(tarjeta.dataset.articuloId)}`;
            }
        });
        lista.addEventListener('keydown', (evento) => {
            const tarjeta = evento.target.closest('[data-articulo-id]');
            if (tarjeta && (evento.key === 'Enter' || evento.key === ' ')) {
                evento.preventDefault();
                window.location.href = `detalle_produc_servi.html?id=${encodeURIComponent(tarjeta.dataset.articuloId)}`;
            }
        });

        renderizar();
    }

    function configurarDetalle(articulos) {
        const botonEditar = document.getElementById('editar-articulo');
        if (!botonEditar) {
            return;
        }

        const parametros = new URLSearchParams(window.location.search);
        const id = parametros.get('id') || 'pos-104';
        const articulo = articulos.find((registro) => registro.id === id);
        if (!articulo) {
            mostrarMensaje('No se encontró el artículo solicitado en esta sesión.', 'error');
            botonEditar.disabled = true;
            document.getElementById('cambiar-estado-articulo').disabled = true;
            return;
        }

        const valores = {
            'nombre-articulo-detalle': articulo.nombre,
            'resumen-articulo-detalle': `${articulo.tipo} · ${articulo.estado} · Código: ${articulo.codigo}`,
            'codigo-articulo-detalle': articulo.codigo,
            'nombre-articulo-dato': articulo.nombre,
            'descripcion-articulo-detalle': articulo.descripcion || 'Sin descripción',
            'tipo-articulo-detalle': articulo.tipo.toUpperCase(),
            'subcuenta-articulo-detalle': articulo.subcuenta || '—',
            'estado-articulo-detalle': articulo.estado.toUpperCase(),
            'costo-articulo-detalle': formatearMoneda(articulo.costo),
            'precio-articulo-detalle': formatearMoneda(articulo.precio),
            'aplica-descuento-detalle': articulo.aplicaDescuento ? 'Sí' : 'No',
            'descuento-articulo-detalle': articulo.aplicaDescuento ? `${articulo.descuento}%` : '—',
            'total-articulo-detalle': formatearMoneda(articulo.total)
        };

        Object.entries(valores).forEach(([idElemento, valor]) => {
            const elemento = document.getElementById(idElemento);
            if (elemento) {
                elemento.textContent = valor;
            }
        });

        botonEditar.addEventListener('click', () => {
            window.location.href = `añadir_produc_servi.html?id=${encodeURIComponent(articulo.id)}`;
        });

        const botonEstado = document.getElementById('cambiar-estado-articulo');
        botonEstado.textContent = articulo.estado === 'Activo' ? 'Inhabilitar' : 'Activar';
        botonEstado.addEventListener('click', () => {
            articulo.estado = articulo.estado === 'Activo' ? 'Inactivo' : 'Activo';
            if (guardarArticulos(articulos)) {
                document.getElementById('resumen-articulo-detalle').textContent =
                    `${articulo.tipo} · ${articulo.estado} · Código: ${articulo.codigo}`;
                document.getElementById('estado-articulo-detalle').textContent = articulo.estado.toUpperCase();
                botonEstado.textContent = articulo.estado === 'Activo' ? 'Inhabilitar' : 'Activar';
            }
        });
    }

    const articulos = cargarArticulos();
    if (articulos) {
        configurarListado(articulos);
        configurarFormulario(articulos);
        configurarDetalle(articulos);
    }
})();


  /* ----------------------- BALANCE GENERAL ----------------------- */

    const inputImagenBalance = document.getElementById("imagen_balance_general");
    const textoImagenBalance = document.getElementById("texto-imagen-balance");
    if (inputImagenBalance && textoImagenBalance) {
        inputImagenBalance.addEventListener("change", function () {
            const archivo = this.files && this.files[0];
            textoImagenBalance.textContent = archivo
                ? `Imagen seleccionada: ${archivo.name}`
                : "Haz clic aquí para seleccionar una imagen (PNG, JPG o WEBP)";
        });
    }
});