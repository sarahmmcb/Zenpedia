import { useEffect, useState } from 'react';
import getTangles from './api/getTangles';
import styles from './Content.module.css';
import TangleCard from './TangleCard';
import type { Tangle } from './types/tangle.js';

export default function Content() {
    const [tangles, setTangles] = useState<Tangle[]>([]);
    const [isLoading, setIsLoading] = useState<boolean>(false);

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
        <div className={styles.content}>
            {isLoading && "Loading..."}
            {(!isLoading && (!tangles || tangles.length == 0)) && "There are no tangles to view"}
            {(!isLoading && tangles && tangles.length > 0) && 
                tangles.map((t: Tangle) => <TangleCard key={t.id} tangle={t} />)}
        </div>
    )
}