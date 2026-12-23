from pathlib import Path
import quickjs

plugin = (Path(__file__).parent / 'js' / 'alpha.js').read_text(encoding='utf-8')
c = quickjs.Context()
c.eval('''globalThis.window={VisorHooks:{filters:{},addFilter(name,fn){(this.filters[name] ||= []).push(fn)}}};
function call(name,value,ctx){for(const f of window.VisorHooks.filters[name]||[])value=f(value,ctx)??value;return value}''')
c.eval(plugin)
assert c.eval("call('ignoreMixAlert',false,{profile:'alpha',location:'ACLARACIONES',kind:'almacen'})===true")
assert c.eval("call('ignoreMixAlert',false,{profile:'alpha',location:'ACLARACIONES',kind:'cuenta'})===false")
assert c.eval("call('ignoreMixAlert',false,{profile:'alpha',location:'OTRA',kind:'almacen'})===false")
assert c.eval("call('ignoreMixAlert',false,{profile:'beta',location:'ACLARACIONES',kind:'almacen'})===false")
assert c.eval("call('ignoreMixAlert',true,{profile:'alpha',location:'OTRA',kind:'almacen'})===true")
c.eval("globalThis.base=Object.freeze([Object.freeze({value:'contiene'})]);globalThis.modes=call('locationMatchModes',base,{profile:'alpha'});")
assert c.eval("base.length===1 && modes.length===2 && modes[1].value==='termina' && modes[1].label==='Termina con'")
assert c.eval("modes[1].match('MA01A1','A1')===true && modes[1].match('MA01A2','A1')===false")
assert c.eval("call('locationMatchModes',base,{profile:'beta'})===base")
print('PASS alpha: excepción de almacén exclusiva y coincidencia de terminación')
