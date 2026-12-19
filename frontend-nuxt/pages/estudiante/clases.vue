<template>
  <div class="max-w-5xl mx-auto space-y-6">
    <!-- Encabezado de Gestión de Clases -->
    <header class="bg-base-blanco rounded-xl border border-base-borde-fuerte p-6 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div>
        <div class="flex items-center gap-2 mb-1">
          <span class="px-2.5 py-0.5 rounded text-[10px] font-bold bg-acento-ambar/15 text-acento-ambar-fuerte uppercase tracking-wider">
            Portal estudiantil • Mis clases
          </span>
        </div>
        <h1 class="text-xl font-bold text-base-texto-primario tracking-tight">
          Mis clases
        </h1>
        <p class="text-xs text-base-texto-secundario mt-0.5">
          Gestiona las asignaturas en las que estás matriculado o ingresa el código de una nueva clase
        </p>
      </div>

      <!-- Tarjeta rápida de inscripción -->
      <div class="flex items-center gap-2">
        <NuxtLink
          to="/estudiante"
          class="min-h-[44px] sm:min-h-0 inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-md border border-base-borde-fuerte text-xs font-semibold text-base-texto-primario hover:bg-base-bg-secundario transition-colors">
          <ArrowLeft :size="14" aria-hidden="true" /> Volver al inicio
        </NuxtLink>
      </div>
    </header>

    <!-- Formulario para Unirse a Nueva Clase -->
    <section data-recorrido="unirse-clase" class="bg-base-blanco rounded-xl border border-base-borde-fuerte p-5 shadow-sm">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h2 class="text-sm font-bold text-base-texto-primario flex items-center gap-2">
            <KeyRound :size="16" class="text-acento-ambar-fuerte" aria-hidden="true" /> ¿Tienes un código de clase?
          </h2>
          <p class="text-xs text-base-texto-secundario mt-0.5">
            Escríbelo o escanea con la cámara del celular el QR que proyecta tu docente.
          </p>
          <p v-if="desdeQr" role="status" class="text-xs font-semibold text-acento-ambar-fuerte mt-1.5">
            {{ isJoining ? 'Escaneaste el código de una clase: te estamos uniendo…' : 'Escaneaste el código de una clase.' }}
          </p>
        </div>

        <form data-recorrido="unirse-formulario" @submit.prevent="handleJoinClass" class="flex flex-wrap items-center gap-2 w-full sm:w-auto">
          <label for="codigo-clase" class="sr-only">Código de clase</label>
          <input
            id="codigo-clase"
            ref="codigoRef"
            v-model="joinCode"
            type="text"
            required
            autocapitalize="characters"
            autocomplete="off"
            spellcheck="false"
            enterkeyhint="go"
            placeholder="Ej.: ALGO-203413"
            @input="alEscribirCodigo"
            class="min-h-[44px] px-3 py-1.5 text-xs font-mono uppercase tracking-wider rounded-md bg-base-blanco border border-base-borde-fuerte focus:border-acento-ambar-fuerte outline-none w-full sm:w-52" />
          <button
            type="submit"
            :disabled="isJoining || !joinCode.trim()"
            class="min-h-[44px] px-4 py-1.5 rounded-md bg-acento-ambar-fuerte hover:bg-acento-ambar text-base-blanco font-bold text-xs transition-colors shadow-sm disabled:opacity-50 whitespace-nowrap">
            <span v-if="isJoining">Inscribiendo...</span>
            <span v-else>Unirse</span>
          </button>
          <EscanerQrClase @codigo="unirseDesdeQr" />
        </form>
      </div>

      <!-- Alerta de éxito o error -->
      <div v-if="feedbackMessage" class="mt-4 p-3 rounded-md text-xs flex items-center gap-2" :class="feedbackIsError ? 'bg-semantico-falla/10 border border-semantico-falla/30 text-semantico-falla' : 'bg-semantico-pasa/10 border border-semantico-pasa/30 text-semantico-pasa'">
        <component :is="feedbackIsError ? CircleAlert : CircleCheck" :size="14" aria-hidden="true" />
        <span>{{ feedbackMessage }}</span>
      </div>
    </section>

    <!-- Lista de Clases en las que estás -->
    <section data-recorrido="lista-clases" class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-sm font-bold text-base-texto-primario flex items-center gap-2">
          <BookOpen :size="16" aria-hidden="true" /> Clases en las que estás ({{ enrolledClasses.length }})
        </h2>
        <button
          @click="fetchEnrollments"
          :disabled="isLoading"
          class="min-h-[44px] sm:min-h-0 text-xs text-acento-ambar-fuerte hover:underline font-semibold flex items-center gap-1">
          <RefreshCw :size="13" aria-hidden="true" /> Actualizar lista
        </button>
      </div>

      <div v-if="isLoading" class="p-12 text-center text-xs text-base-texto-secundario bg-base-blanco rounded-xl border border-base-borde-sutil">
        <Loader2 :size="14" class="inline-block animate-spin mr-2" aria-hidden="true" /> Cargando tus asignaturas matriculadas...
      </div>

      <div v-else-if="enrolledClasses.length === 0" class="p-12 text-center bg-base-blanco rounded-xl border border-base-borde-fuerte text-xs space-y-3">
        <GraduationCap :size="30" class="mx-auto text-slate-500" aria-hidden="true" />
        <h3 class="font-bold text-sm text-base-texto-primario">Aún no estás matriculado en ninguna clase</h3>
        <p class="text-base-texto-secundario max-w-md mx-auto">
          Solicita el código de clase a tu docente de la Universidad de Córdoba o ingresa el código de demostración en el formulario superior para comenzar tu aprendizaje adaptativo.
        </p>
      </div>

      <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div
          v-for="(item, i) in enrolledClasses"
          :key="item.id"
          class="bg-base-blanco rounded-xl border p-5 pt-0 shadow-sm flex flex-col justify-between transition-all hover:shadow-md overflow-hidden"
          :class="isActiveClass(item.class?.id) ? 'border-acento-ambar ring-1 ring-acento-ambar' : 'border-base-borde-fuerte'">
          <div>
            <!-- La franja con el color de portada de la clase, como en su presentación. -->
            <div class="-mx-5 h-3 mb-4" :style="{ backgroundColor: item.class?.portada ?? colorDeClase(i) }" aria-hidden="true" />
            <div class="flex items-start justify-between gap-2 mb-2">
              <span class="px-2 py-0.5 rounded text-[10px] font-bold font-mono tracking-wider bg-base-bg-secundario border border-base-borde-fuerte text-base-texto-primario">
                {{ item.class?.code || 'SIN CÓDIGO' }}
              </span>
              <span v-if="isActiveClass(item.class?.id)" class="px-2 py-0.5 rounded text-[10px] font-bold bg-semantico-pasa/10 text-semantico-pasa flex items-center gap-1">
                <span class="w-1.5 h-1.5 rounded-full bg-semantico-pasa"></span> Activa ahora
              </span>
            </div>

            <h3 class="font-bold text-sm text-base-texto-primario tracking-tight line-clamp-2 mb-1">
              {{ item.class?.name || 'Clase sin título' }}
            </h3>

            <p class="text-xs text-base-texto-secundario line-clamp-2 mb-3">
              {{ item.class?.description || 'Sin descripción disponible para esta asignatura.' }}
            </p>

            <div class="text-xs text-base-texto-secundario flex items-center gap-1.5 mb-4">
              <UserRound :size="16" aria-hidden="true" />
              <span class="font-medium text-base-texto-primario">
                {{ item.class?.teacher?.fullName || 'Docente asignado' }}
              </span>
            </div>
          </div>

          <div class="pt-3 border-t border-base-borde-sutil flex items-center justify-between gap-2">
            <span v-if="formatDate(item.joinedAt)" class="text-[11px] text-base-texto-secundario">
              Inscrito el {{ formatDate(item.joinedAt) }}
            </span>
            <span v-else class="text-[11px] text-base-texto-secundario"></span>

            <button
              @click="selectActiveClass(item)"
              class="min-h-[44px] sm:min-h-0 px-3.5 py-1.5 rounded-md font-bold text-xs transition-colors"
              :class="isActiveClass(item.class?.id) ? 'bg-base-bg-secundario text-base-texto-primario hover:bg-base-borde-fuerte' : 'bg-acento-ambar-fuerte hover:bg-acento-ambar text-base-blanco shadow-sm'">
              {{ isActiveClass(item.class?.id) ? 'Ver contenido' : 'Cambiar a esta clase' }}
            </button>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { useClasesEstudiante, type MatriculaEstudiante as EnrollmentItem } from '~/composables/useClasesEstudiante'
import { useStudentStore } from '~/stores/student'
import { ArrowLeft, BookOpen, CircleAlert, CircleCheck, GraduationCap, KeyRound, Loader2, RefreshCw, UserRound } from 'lucide-vue-next'
import { AVISO_CLAVE_EN_CODIGO, normalizarCodigo, codigoMientrasEscribe, pareceClaveDeGoogle } from '~/utils/codigoClase'
import { colorDeClase } from '~/utils/pestanasClase'
const { messageOf } = useApiErrorMessage()

definePageMeta({
  layout: 'student'
})

const accionesClases = useClasesEstudiante()
const studentStore = useStudentStore()

const enrolledClasses = ref<EnrollmentItem[]>([])
const isLoading = ref(false)
const joinCode = ref('')
// La clave de Google pegada aquí por error: se borra y se dice dónde va (prueba con usuarios y simulación del 20/11).
function alEscribirCodigo() {
  if (pareceClaveDeGoogle(joinCode.value)) {
    joinCode.value = ''
    feedbackMessage.value = AVISO_CLAVE_EN_CODIGO
    feedbackIsError.value = true
    return
  }
  joinCode.value = codigoMientrasEscribe(joinCode.value)
}
const route = useRoute()
const desdeQr = ref(false)
const codigoRef = ref<HTMLInputElement | null>(null)
const isJoining = ref(false)
const feedbackMessage = ref('')
const feedbackIsError = ref(false)

async function fetchEnrollments() {
  isLoading.value = true
  try {
    const res = await accionesClases.listar()
    if (Array.isArray(res)) {
      enrolledClasses.value = res
    }
  } catch (err) {
    console.error('[STIRE] Error al listar matrículas:', err)
  } finally {
    isLoading.value = false
  }
}

async function handleJoinClass() {
  if (!joinCode.value.trim()) return

  isJoining.value = true
  feedbackMessage.value = ''
  feedbackIsError.value = false

  try {
    await accionesClases.unirse(normalizarCodigo(joinCode.value))

    feedbackMessage.value = '¡Te has matriculado exitosamente en la clase!'
    feedbackIsError.value = false
    joinCode.value = ''
    desdeQr.value = false
    
    // Recargar matrículas y actualizar store
    await fetchEnrollments()
    await studentStore.fetchStudentData()
  } catch (err) {
    const { status } = useApiErrorMessage().extract(err)

    feedbackIsError.value = true
    if (status === 409) {
      feedbackMessage.value = 'Ya estás matriculado en esta clase.'
    } else if (status === 404) {
      feedbackMessage.value = 'Código de clase inválido o no encontrado. Verifica con tu docente.'
    } else {
      feedbackMessage.value = messageOf(err, 'No fue posible unirse a la clase.')
    }
  } finally {
    isJoining.value = false
  }
}

// Sugerencia n.º 14 (Jorge, 16/10): escanear el QR ya es la decisión de unirse; no hace falta pulsar «Unirse» después.
function unirseDesdeQr(codigo: string) {
  joinCode.value = codigo
  desdeQr.value = true
  return handleJoinClass()
}

function isActiveClass(classId?: number): boolean {
  if (!classId) return false
  return studentStore.currentClassId === classId
}

function selectActiveClass(item: EnrollmentItem) {
  if (item.class) {
    studentStore.selectClass(item.class.id, item.class.name, item.class.teacher?.fullName)
    navigateTo('/estudiante')
  }
}

function formatDate(dateStr?: string): string | null {
  if (!dateStr) return null
  try {
    const d = new Date(dateStr)
    if (isNaN(d.getTime())) return null
    return d.toLocaleDateString('es-CO', {
      day: 'numeric',
      month: 'short',
      year: 'numeric'
    })
  } catch {
    return null
  }
}

onMounted(() => {
  fetchEnrollments()
  // Llegó escaneando el QR de la clase (…/estudiante/clases?codigo=ALGO-7KQ2): se une de una vez. El código se quita
  // de la dirección para que recargar la página no lo intente otra vez.
  const codigo = typeof route.query.codigo === 'string' ? normalizarCodigo(route.query.codigo) : ''
  if (codigo) {
    navigateTo({ path: route.path, query: {} }, { replace: true })
    unirseDesdeQr(codigo)
  }
})
</script>
