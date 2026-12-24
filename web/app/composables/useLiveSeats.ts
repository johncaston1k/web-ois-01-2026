import type { MaybeRefOrGetter } from 'vue'
import type { EventItem } from '~/types/api'

export const useLiveSeats = () => useState<Record<number, number>>('live-seats', () => ({}))

export function useFreeSeats(event: MaybeRefOrGetter<Pick<EventItem, 'id' | 'free_seats'>>) {
    const live = useLiveSeats()
    return computed(() => {
        const { id, free_seats } = toValue(event)
        return live.value[id] ?? free_seats
    })
}

export const useSeatStatus = () => useState<Record<number, string>>('seat-status', () => ({}))
export const useLimits = () => useState<Record<number, number>>('limits', () => ({}))
export const useConnected = () => useState('connected', () => false)
export const useStreamsActive = () => useState('streams-active', () => true)
export const useSnapshotReady = () => useState('snapshot-ready', () => false)
