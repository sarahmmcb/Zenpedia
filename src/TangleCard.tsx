import type { Tangle } from "./types/tangle";
import styles from "./TangleCard.module.css";
import Pill from "./shared/Pill";

export interface TangleCardProps {
    key: string,
    tangle: Tangle
}
// `images\\${tangle.image}`
export default function TangleCard (props: TangleCardProps) {
    const tangle = props.tangle;
    const imageSrc = new URL(`./images/${tangle.image}`, import.meta.url).href;

    return (
        <>
            <div className={styles.card}>
                <div className={styles.image}>
                    <img className={styles.image} src={imageSrc} alt={`${tangle.name}: ${tangle.description}`} />
                </div>
                <div className={styles.text}>
                    <div> {tangle.name} </div>
                    <p> {tangle.description} </p>
                    <p>
                        {tangle.tags.map(t => <Pill text={t} color={t} />)}
                    </p>
                </div>
            </div>
        </>
    )
}