export type TangleTag = 'light' | 'medium' | 'dark' | 'geometric' | 'botanical' | 'grid-based';

export interface Tangle {
    id: string,
    name: string,
    image: string,
    description: string,
    tags: TangleTag[]
}
