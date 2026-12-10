s=open('/home/claude/cs13/src.html').read()
s=s.replace('<style>/*FONTS*/</style>','<style>'+open('/home/claude/cs13/fonts.css').read()+'</style>',1)
open('/home/claude/cs13/index.html','w').write(s)
