import styles from "./Pill.module.css";

export interface PillProps {
    text: string,
    color: string
}

const Pill = (props: PillProps) => {
    const text = props.text;
    const color = props.color;
    const colorClassName = styles[`pill-${color}`] ?? "";

    return (
        <span className={`${styles.pill} ${colorClassName}`}>
            {text}
        </span>
    );
}

export default Pill;