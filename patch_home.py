p='index.html'
s=open(p,encoding='utf-8').read()
insert = r'''
        <article class="project" aria-labelledby="powercontrol-title">
          <div class="project-head">
            <img src="https://raw.githubusercontent.com/Fand-labs/PowerControl/main/assets/icon.svg" alt="" width="44" height="44">
            <div>
              <h3 id="powercontrol-title">PowerControl</h3>
              <p class="kind">Windows CPU power profile switcher</p>
            </div>
          </div>
          <p>Switch between minimum power and maximum performance CPU modes from the system tray. Restores the original power plan on exit. Single instance, native Win32.</p>
          <ul class="chips">
            <li>Windows 10/11 x86</li><li>C &middot; Win32</li><li>MIT license</li><li>v1.0.0</li>
          </ul>
          <div class="project-links">
            <a href="https://github.com/Fand-labs/PowerControl">GitHub</a>
            <a href="https://github.com/Fand-labs/PowerControl/releases/latest">Download</a>
          </div>
        </article>

        <article class="project" aria-labelledby="netspeedmonitor-title">
          <div class="project-head">
            <img src="https://raw.githubusercontent.com/Fand-labs/NetSpeedMonitor/main/src/resources/netspeed.svg" alt="" width="44" height="44">
            <div>
              <h3 id="netspeedmonitor-title">Net Speed Monitor</h3>
              <p class="kind">Real-time network speed overlay</p>
            </div>
          </div>
          <p>Real-time network speed overlay for Windows with system tray controls, interface selection and auto-start option.</p>
          <ul class="chips">
            <li>Windows 10/11 x64</li><li>C++ &middot; CMake</li><li>MIT license</li><li>v1.0.0</li>
          </ul>
          <div class="project-links">
            <a href="https://github.com/Fand-labs/NetSpeedMonitor">GitHub</a>
            <a href="https://github.com/Fand-labs/NetSpeedMonitor/releases/latest">Download</a>
          </div>
        </article>
'''
marker = '        </article>\n      </div>'
idx = s.rfind(marker)
assert idx != -1
s = s[:idx+len('        </article>\n')] + insert + s[idx+len('        </article>\n'):]
open(p,'w',encoding='utf-8').write(s)
print('ok')
