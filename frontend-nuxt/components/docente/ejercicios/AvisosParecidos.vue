<template>
  <!-- Avisos de casillas (tipo y nivel) con menos parecidos de los recomendados (T6). Cada uno nombra su ejercicio y
       lleva a él: «Abrir» lo edita y «Crear variante» copia ese mismo ejercicio y abre la copia. -->
  <div v-if="casillas.length > 0" class="space-y-1.5 pt-1">
    <div v-for="c in casillas" :key="c.activityId"
      class="p-2.5 rounded-md bg-acento-ambar/10 border border-acento-ambar/30 text-[11px] flex flex-wrap items-center justify-between gap-x-3 gap-y-1 text-base-texto-primario">
      <span class="min-w-0 flex-1">
        {{ c.typeName }}, nivel {{ c.level }}: {{ c.tiene === 1 ? 'tiene 1 ejercicio' : `tiene ${c.tiene} ejercicios` }} («{{ c.title }}»); se recomiendan {{ c.recomendados }}.
        {{ c.recomendados === 3 ? 'Con un solo intento, los parecidos son la forma de volver a intentarlo sin repetir la misma pregunta.' : 'Una variante ayuda en los reintentos y repasos.' }}
      </span>
      <span class="shrink-0 inline-flex items-center gap-3">
        <button v-if="abrible(c.activityId)" type="button" class="min-h-[44px] sm:min-h-0 font-bold text-base-texto-primario hover:underline inline-flex items-center gap-1"
          :aria-label="`Abrir «${c.title}»`" @click="emit('abrir', c.activityId)">
          <Pencil :size="12" aria-hidden="true" /> Abrir «{{ c.title }}»
        </button>
        <button type="button" :disabled="ocupado" class="min-h-[44px] sm:min-h-0 font-bold text-acento-ambar-fuerte hover:underline inline-flex items-center gap-1 disabled:opacity-50"
          @click="emit('variante', c.activityId)">
          <Copy :size="12" aria-hidden="true" /> Crear variante
        </button>
      </span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Copy, Pencil } from 'lucide-vue-next'

defineProps<{
  casillas: Array<{ level: string; typeName: string; activityId: number; title: string; tiene: number; recomendados: number }>
  ocupado: boolean
  abrible: (id: number) => boolean
}>()
const emit = defineEmits<{ (e: 'abrir', id: number): void; (e: 'variante', id: number): void }>()
</script>
