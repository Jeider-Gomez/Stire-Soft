import { onMounted, ref } from 'vue'
import { useAuthStore } from '~/stores/auth'
import { resumenRecordados, type NombreCalidad } from '~/utils/escalaResultados'

/** Resumen de aprobados de los últimos 30 días para la pantalla de Repasos. */
export function useResumenRecordados() {
  const api = useApi()
  const auth = useAuthStore()
  const resumen = ref<ReturnType<typeof resumenRecordados> | null>(null)

  onMounted(async () => {
    const id = auth.user?.id
    if (!id) return
    try {
      const datos = await api.get<{ escala?: Record<NombreCalidad, number> }>(`/analytics/student/${id}/calibracion`)
      if (datos.escala) resumen.value = resumenRecordados(datos.escala)
    } catch {
      // El resumen es complementario; Repasos sigue funcionando si Analytics no responde.
    }
  })

  return { resumen }
}
