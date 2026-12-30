/**
 * Educamob Escola Digital — Guarda de Evolução Programada
 * Desconecta sessões ativas e redireciona para a tela de aviso quando ativo.
 */
(function () {
  var WATCH_INTERVAL_MS = 60 * 1000;
  var SIGN_OUT_TIMEOUT_MS = 1200;
  var LOGIN_REDIRECT_URL = "../login/index.html";
  var STATUS_URL = "../../shared/js/evolucao-status.json";

  var watcherStarted = false;
  var logoutInProgress = false;

  function isLoginPage() {
    try {
      var p = (window.location.pathname || "").toLowerCase();
      return p.indexOf("/apps/login") !== -1 || /\/login(\/index\.html|\/)?$/.test(p);
    } catch (e) {
      return false;
    }
  }

  function isActive() {
    return Boolean(
      window.EDUCAMOB_EVOLUCAO_CONFIG &&
      window.EDUCAMOB_EVOLUCAO_CONFIG.ativo === true
    );
  }

  function clearStorageTokens(storage) {
    if (!storage) return;
    try {
      var keysToRemove = [];
      for (var i = 0; i < storage.length; i++) {
        var k = storage.key(i);
        if (k && (k.indexOf("sb-") === 0 || k.indexOf("supabase.auth.token") !== -1)) {
          keysToRemove.push(k);
        }
      }
      for (var j = 0; j < keysToRemove.length; j++) {
        storage.removeItem(keysToRemove[j]);
      }
    } catch (e) {}
  }

  function clearLocalAuthTokens() {
    try {
      clearStorageTokens(window.localStorage);
      clearStorageTokens(window.sessionStorage);
    } catch (e) {}
  }

  function withTimeout(promise, ms) {
    return Promise.race([
      Promise.resolve(promise).catch(function () {}),
      new Promise(function (resolve) {
        setTimeout(resolve, ms);
      })
    ]);
  }

  async function forceLogout(redirectUrl) {
    if (logoutInProgress) return;
    logoutInProgress = true;

    // 1. Remoção síncrona imediata dos tokens locais
    clearLocalAuthTokens();

    // 2. Tentativa de signOut no Supabase Auth com timeout curto
    try {
      var tasks = [];
      if (window.supabaseClient && window.supabaseClient.auth && typeof window.supabaseClient.auth.signOut === "function") {
        tasks.push(withTimeout(window.supabaseClient.auth.signOut(), SIGN_OUT_TIMEOUT_MS));
      }
      if (
        window.supabase &&
        window.supabase !== window.supabaseClient &&
        window.supabase.auth &&
        typeof window.supabase.auth.signOut === "function"
      ) {
        tasks.push(withTimeout(window.supabase.auth.signOut(), SIGN_OUT_TIMEOUT_MS));
      }
      if (tasks.length > 0) {
        await Promise.all(tasks);
      }
    } catch (e) {}

    // 3. Segunda varredura para evitar recriação tardia de token
    clearLocalAuthTokens();

    logoutInProgress = false;

    if (redirectUrl) {
      try {
        window.location.replace(redirectUrl);
      } catch (e) {
        window.location.href = redirectUrl;
      }
    }
  }

  function enforceIfActive() {
    if (!isActive()) return false;

    if (isLoginPage()) {
      forceLogout(null);
    } else {
      try {
        document.documentElement.style.visibility = "hidden";
      } catch (e) {}
      forceLogout(LOGIN_REDIRECT_URL);
    }
    return true;
  }

  function startWatcher() {
    if (watcherStarted || isActive()) return;
    watcherStarted = true;

    var checking = false;
    var checkRemoteStatus = async function () {
      if (checking) return;
      checking = true;
      try {
        var res = await fetch(STATUS_URL + "?t=" + Date.now(), {
          cache: "no-store",
          headers: { "Cache-Control": "no-cache" }
        });
        if (!res.ok) return;
        var data = await res.json();
        if (data && data.ativo === true) {
          if (isLoginPage()) {
            window.location.reload();
          } else {
            try {
              document.documentElement.style.visibility = "hidden";
            } catch (e) {}
            await forceLogout(LOGIN_REDIRECT_URL);
          }
        }
      } catch (e) {
        // Silencia oscilações de rede ou ausência do arquivo em dev
      } finally {
        checking = false;
      }
    };

    setInterval(checkRemoteStatus, WATCH_INTERVAL_MS);

    document.addEventListener("visibilitychange", function () {
      if (document.visibilityState === "visible") {
        checkRemoteStatus();
      }
    });
  }

  window.EducamobEvolucao = {
    isActive: isActive,
    forceLogout: forceLogout,
    enforceIfActive: enforceIfActive,
    startWatcher: startWatcher
  };

  if (!enforceIfActive()) {
    startWatcher();
  }
})();
