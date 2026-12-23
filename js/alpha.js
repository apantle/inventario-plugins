// Plugin alpha: reglas de prueba para el visor de inventario.
(() => {
  'use strict';
  const hooks = window.VisorHooks;
  if (!hooks) return;

  hooks.addFilter('ignoreMixAlert', (ignore, context) => {
    if (context.profile === 'alpha' && context.kind === 'almacen' && context.location === 'ACLARACIONES') return true;
    return ignore;
  });

  // Requiere el hook locationMatchModes del visor de la PR 3 actualizada.
  hooks.addFilter('locationMatchModes', (modes, context) => {
    if (context.profile !== 'alpha') return modes;
    return modes.concat([{
      value: 'termina', label: 'Termina con', description: 'termina con ',
      match: (location, term) => location.endsWith(term)
    }]);
  });
})();
