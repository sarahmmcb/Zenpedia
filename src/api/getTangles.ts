import type { Tangle } from '../types/tangle.js';

export default async function getTangles(): Promise<Tangle[]> {
    const response = await fetch('http://localhost:3000/tangles');

    if (!response.ok) {
        throw new Error(`Failed to fetch tangles: ${response.status}`);
    }

    return (await response.json()) as Tangle[];
}
