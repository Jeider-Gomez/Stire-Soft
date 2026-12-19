// https://nuxt.com/docs/api/configuration/nuxt-config
import type { OutputOptions } from 'rollup'

// P59 (se aplica en `hooks['vite:extendConfig']`, abajo). Nuxt compila con su propio Vite 7, que usa Rollup 4: por eso el tipo es el de Rollup.
// Los tipos de la configuración salen del Vite 8 que instalan las devtools (usa Rolldown, sin
// `experimentalMinChunkSize`); como constante aparte se comprueba contra Rollup, el que de verdad corre, sin un cast.
const salidaRollup: OutputOptions = {
  manualChunks: (id: string) => (/[\\/]node_modules[\\/]lucide-vue-next[\\/]/.test(id) ? 'iconos' : undefined),
  experimentalMinChunkSize: 10_000,
}

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: false },

  // Aplicación de una sola página: no hay rutas de servidor ni useFetch, la sesión vive en una
  // cookie leída en el navegador y todas las peticiones salen del cliente. Sin SSR se publica
  // como archivos estáticos (`nuxi generate`) en cualquier hosting gratuito con ancho de banda
  // ilimitado, sin funciones serverless ni desajustes de hidratación entre servidor y cliente.
  ssr: false,

  modules: [
    '@nuxtjs/tailwindcss',
    '@pinia/nuxt'
  ],

  css: [
    // Primero las variables de los temas (claro, oscuro, alto contraste): main.css y las pantallas las usan.
    '~/assets/css/temas.css',
    '~/assets/css/main.css',
    // Menú lateral v3 de los tres roles (Fase B): color por sección.
    '~/assets/css/menu-v3.css', '~/assets/css/entrar-v3.css',
    '~/assets/css/inicio-v3.css',
    '~/assets/css/cuenta-v3.css',
    // Portátiles con poca altura: compacta márgenes y portadas para tener lo importante a la mano (16/11).
    '~/assets/css/pantalla-baja.css',
    // Panel del docente v3 (Fase E): cabeceras, cifras y tarjetas como los cuadros «D3-*».
    '~/assets/css/docente-v3.css',
    // Competencias (P39): colores de cada nivel en claro, oscuro y alto contraste.
    '~/assets/css/competencias-v3.css',
    // Aspecto del panel del docente (rediseño R0): solo actúa dentro de [data-panel="docente"].
    '~/assets/css/panel-docente.css'
  ],

  app: {
    head: {
      title: 'STIRE — Sistema tutor inteligente',
      htmlAttrs: {
        lang: 'es'
      },
      meta: [
        { charset: 'utf-8' },
        // interactive-widget: en Android el teclado achica la página y no solo lo visible; así el Tutor y las barras fijas quedan
        // encima del teclado (12/10). iPhone lo ignora y lo resuelve composables/useAreaVisible.ts.
        { name: 'viewport', content: 'width=device-width, initial-scale=1, interactive-widget=resizes-content' },
        { name: 'description', content: 'Sistema Tutor Inteligente con Repetición Espaciada y Evaluación Automática' }
      ],
      link: [
        // El logo en la pestaña (scripts/identidad/exportar-png.js): SVG nítido; PNG y .ico para los navegadores que no
        // usan SVG; y el ícono que iPhone y Android ponen al añadir STIRE a la pantalla de inicio.
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' },
        { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32.png' },
        { rel: 'icon', type: 'image/x-icon', sizes: '16x16 32x32', href: '/favicon.ico' },
        { rel: 'apple-touch-icon', sizes: '180x180', href: '/apple-touch-icon.png' }
      ]
    }
  },

  runtimeConfig: {
    public: {
      apiBase: process.env.NUXT_PUBLIC_API_BASE || 'http://localhost:3001',
      // Gatea el acceso-rápido de demostración en login.vue. Apagado por
      // defecto: no debe estar en el flujo de autenticación de producción.
      // Los botones, cuando están visibles, hacen login real — nunca fabrican
      // un token (ver stores/auth.ts, switchRoleForDemo). Defensa en
      // profundidad: aunque NUXT_PUBLIC_DEMO_MODE quede en "true" por error en
      // un despliegue real, NODE_ENV=production lo anula igual.
      demoMode: process.env.NUXT_PUBLIC_DEMO_MODE === 'true' && process.env.NODE_ENV !== 'production'
    }
  },

  typescript: {
    strict: true
  },

  // P59: en un celular con conexión lenta cada página pedía 210–250 archivos (medido el 19/12 con
  // scripts/v3/medir-partida.mjs), la mitad de menos de 2 KB: cada ícono de Lucide y cada utilidad pequeña era un
  // archivo aparte, y con 0,5 s de latencia por ronda eso suma más que el peso. Los íconos van en un solo archivo y
  // Rollup junta los trozos pequeños sin efectos secundarios; las páginas y las librerías grandes (editor de código,
  // recorrido guiado) siguen cargándose solo cuando se usan. Nuxt compila con su propio Vite 7 (Rollup 4).
  hooks: {
    'vite:extendConfig'(config) {
      // Nuxt ya trae `build.rollupOptions.output` (nombres de archivo); se le suman las dos opciones.
      const opciones = config.build?.rollupOptions
      if (!opciones || Array.isArray(opciones.output)) return
      // Object.assign une la salida de Rollup con la que ya trae Nuxt sin exigir que los dos tipos coincidan (arriba).
      opciones.output = Object.assign(opciones.output ?? {}, salidaRollup)
    },
  },
})

