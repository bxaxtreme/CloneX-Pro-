export const formatDate=(s:string)=>new Intl.DateTimeFormat(undefined,{dateStyle:'medium'}).format(new Date(s));export const shortId=(s:string)=>s.slice(0,8);
