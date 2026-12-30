/**
 * Educamob Escola Digital - Auth Guard
 * Protege as rotas privadas. Deve ser incluído após o supabase-client.js
 */

(async function() {
    if (!window.supabaseClient) {
        console.error("Supabase client não encontrado. O Auth Guard precisa do supabase-client.js carregado antes dele.");
        return;
    }

    // Se as chaves ainda não foram configuradas, não faremos o bloqueio rígido 
    // para evitar tela branca em desenvolvimento (antes da inserção das chaves).
    if (SUPABASE_URL.includes('COLE_AQUI')) {
        console.warn("Auth Guard Desativado: Chaves do Supabase não configuradas.");
        return;
    }

    // Verifica Modo Evolução Programada antes de liberar a rota
    let evolucaoAtiva = Boolean(
        window.EDUCAMOB_EVOLUCAO_CONFIG && window.EDUCAMOB_EVOLUCAO_CONFIG.ativo === true
    );
    if (!evolucaoAtiva) {
        try {
            const statusRes = await fetch(`../../shared/js/evolucao-status.json?t=${Date.now()}`, {
                cache: 'no-store',
                headers: { 'Cache-Control': 'no-cache' }
            });
            if (statusRes.ok) {
                const statusData = await statusRes.json();
                if (statusData && statusData.ativo === true) {
                    evolucaoAtiva = true;
                }
            }
        } catch (e) {
            // Silencioso caso o arquivo não exista em ambiente local
        }
    }

    if (evolucaoAtiva) {
        try {
            const keysToRemove = [];
            for (let i = 0; i < localStorage.length; i++) {
                const k = localStorage.key(i);
                if (k && (k.startsWith('sb-') || k.includes('supabase.auth.token'))) {
                    keysToRemove.push(k);
                }
            }
            keysToRemove.forEach((k) => localStorage.removeItem(k));
        } catch (e) {}

        try {
            await window.supabaseClient.auth.signOut();
        } catch (e) {}

        window.location.replace('../login/index.html');
        return;
    }

    const { data, error } = await window.supabaseClient.auth.getSession();
    
    if (error || !data.session) {
        console.log("Acesso Negado: Usuário não autenticado. Redirecionando...");
        // Como todos os apps estão na pasta /apps/, o caminho ../login/index.html funciona.
        window.location.href = '../login/index.html';
    } else {
        console.log("Acesso Liberado: Sessão válida encontrada.");
    }
})();
