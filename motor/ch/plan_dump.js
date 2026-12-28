const p=require('./plan')(process.argv[2]);require('fs').writeFileSync('plan.json',JSON.stringify(p));console.log(p.total)
