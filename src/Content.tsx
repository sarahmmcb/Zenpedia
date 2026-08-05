import { useEffect, useState } from 'react';
import getTangles from './api/getTangles';
import styles from './Content.module.css';
import TangleCard from './TangleCard';
import type { Tangle, TangleTag } from './types/tangle.js';

const availableTags: TangleTag[] = ['light', 'medium', 'dark', 'geometric', 'botanical', 'grid-based'];

export default function Content() {
    const [tangles, setTangles] = useState<Tangle[]>([]);
    const [isLoading, setIsLoading] = useState<boolean>(false);
    const [selectedTags, setSelectedTags] = useState<TangleTag[]>([]);

    const toggleTag = (tag: TangleTag) => {
        setSelectedTags((currentTags) => {
            if (currentTags.includes(tag)) {
                return currentTags.filter((currentTag) => currentTag !== tag);
            }

            return [...currentTags, tag];
        });
    };

    const clearSelectedTags = () => {
        setSelectedTags([]);
    };

    const filteredTangles = selectedTags.length === 0
        ? tangles
        : tangles.filter((tangle) => tangle.tags.some((tag) => selectedTags.includes(tag)));

    useEffect(() => {
        setIsLoading(true);
        const fetchTangles = async () => {
            const data = await getTangles();
            setTangles(data)
            setIsLoading(false)
        }

        fetchTangles();

    }, []);

    return (
        <div className={styles.wrapper}>
            <div className={styles.filterBar}>
                <details className={styles.dropdown}>
                    <summary className={styles.dropdownSummary}>
                        Filter tags {selectedTags.length > 0 ? `(${selectedTags.length})` : ''}
                    </summary>
                    <div className={styles.dropdownContent}>
                        {availableTags.map((tag) => (
                            <label key={tag} className={styles.tagOption}>
                                <input
                                    type="checkbox"
                                    checked={selectedTags.includes(tag)}
                                    onChange={() => toggleTag(tag)}
                                />
                                {tag}
                            </label>
                        ))}
                        <button
                            type="button"
                            className={styles.clearButton}
                            onClick={clearSelectedTags}
                            disabled={selectedTags.length === 0}
                        >
                            Clear filters
                        </button>
                    </div>
                </details>
            </div>

            <div className={styles.content}>
                {isLoading && "Loading..."}
                {(!isLoading && (!filteredTangles || filteredTangles.length === 0)) && "There are no tangles to view"}
                {(!isLoading && filteredTangles && filteredTangles.length > 0) &&
                    filteredTangles.map((t: Tangle) => <TangleCard key={t.id} tangle={t} />)}
            </div>
        </div>
    )
}