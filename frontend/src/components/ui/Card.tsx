import type {HTMLAttributes} from 'react';export default function Card(p:HTMLAttributes<HTMLDivElement>){return <div {...p} className={`panel rounded-2xl ${p.className||''}`}>{p.children}</div>}
