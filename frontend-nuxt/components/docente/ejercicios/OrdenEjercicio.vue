<template>
  <!-- Subir o bajar un ejercicio dentro de su grupo; el estudiante ve la lección en este orden. -->
  <span class="inline-flex">
    <button type="button" :disabled="primero || ocupado" :aria-label="`Subir ${titulo}`" title="Subir"
      class="min-h-[44px] min-w-[36px] sm:min-h-0 sm:min-w-0 p-1 rounded text-slate-600 hover:text-base-texto-primario hover:bg-base-bg-secundario disabled:opacity-30 focus:outline-none focus:ring-2 focus:ring-acento-ambar-fuerte"
      @click="emit('mover', -1)"><ChevronUp :size="14" aria-hidden="true" /></button>
    <button type="button" :disabled="ultimo || ocupado" :aria-label="`Bajar ${titulo}`" title="Bajar"
      class="min-h-[44px] min-w-[36px] sm:min-h-0 sm:min-w-0 p-1 rounded text-slate-600 hover:text-base-texto-primario hover:bg-base-bg-secundario disabled:opacity-30 focus:outline-none focus:ring-2 focus:ring-acento-ambar-fuerte"
      @click="emit('mover', 1)"><ChevronDown :size="14" aria-hidden="true" /></button>
  </span>
</template>

<script setup lang="ts">
import { ChevronDown, ChevronUp } from 'lucide-vue-next'

defineProps<{ titulo: string; primero: boolean; ultimo: boolean; ocupado: boolean }>()
const emit = defineEmits<{ (e: 'mover', direccion: -1 | 1): void }>()
</script>
