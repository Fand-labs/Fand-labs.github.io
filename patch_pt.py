p='pt-BR/index.html'
s=open(p,encoding='utf-8').read()
insert = r'''
        <article class="project" aria-labelledby="powercontrol-title">
          <div class="project-head">
            <img src="https://raw.githubusercontent.com/Fand-labs/PowerControl/main/assets/icon.svg" alt="" width="44" height="44">
            <div>
              <h3 id="powercontrol-title">PowerControl</h3>
              <p class="kind">Alternador de perfil de energia da CPU</p>
            </div>
          </div>
          <p>Alterna entre modos de economia e alto desempenho de CPU pela bandeja do sistema. Restaura o plano original ao sair. Instancia unica, Win32 nativo.</p>
          <ul class="chips">
            <li>Windows 10/11 x86</li><li>C &middot; Win32</li><li>Licenca MIT</li><li>v1.0.0</li>
          </ul>
          <div class="project-links">
            <a href="https://github.com/Fand-labs/PowerControl">GitHub</a>
            <a href="https://github.com/Fand-labs/PowerControl/releases/latest">Baixar</a>
          </div>
        </article>

        <article class="project" aria-labelledby="netspeedmonitor-title">
          <div class="project-head">
            <img src="https://raw.githubusercontent.com/Fand-labs/NetSpeedMonitor/main/src/resources/netspeed.svg" alt="" width="44" height="44">
            <div>
              <h3 id="netspeedmonitor-title">Net Speed Monitor</h3>
              <p class="kind">Overlay de velocidade de rede em tempo real</p>
            </div>
          </div>
          <p>Overlay de velocidade de rede em tempo real para Windows com controles na bandeja, selecao de interface e opcao de auto-inicio.</p>
          <ul class="chips">
            <li>Windows 10/11 x64</li><li>C++ &middot; CMake</li><li>Licenca MIT</li><li>v1.0.0</li>
          </ul>
          <div class="project-links">
            <a href="https://github.com/Fand-labs/NetSpeedMonitor">GitHub</a>
            <a href="https://github.com/Fand-labs/NetSpeedMonitor/releases/latest">Baixar</a>
          </div>
        </article>
'''
marker = '        </article>\n      </div>'
idx = s.rfind(marker)
assert idx != -1
s = s[:idx+len('        </article>\n')] + insert + s[idx+len('        </article>\n'):]
open(p,'w',encoding='utf-8').write(s)
print('ok')
