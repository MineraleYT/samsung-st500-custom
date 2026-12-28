import ghidra.app.script.GhidraScript; import ghidra.program.model.address.*; import ghidra.program.model.symbol.*; import ghidra.app.decompiler.*; import ghidra.program.model.listing.*; import java.nio.file.*; import java.util.*; import java.util.concurrent.*; import java.io.*;
public class DecAll extends GhidraScript { public void run() throws Exception {
 String[] a=getScriptArgs(); List<Function> fs=new ArrayList<>(); int miss=0;
 for(String l: Files.readAllLines(Paths.get(a[0]))){ String[] p=l.split(" ",2); Address x=toAddr(Long.parseLong(p[0],16)); 
  try{ disassemble(x); Function f=getFunctionAt(x); if(f==null) f=createFunction(x,p[1]); else if(!f.getName().equals(p[1])) f.setName(p[1],SourceType.USER_DEFINED); if(f==null){miss++;continue;} fs.add(f);}catch(Exception e){miss++;} }
 int rn=0; SymbolIterator it=currentProgram.getSymbolTable().getAllSymbols(false); List<Symbol> L=new ArrayList<>(); while(it.hasNext()){Symbol y=it.next(); String q=y.getName(); if(q.contains("LC")&&q.matches("[._$]*LC\\d+.*")||q.startsWith("__FUNCTION__")||q.startsWith("__func__")) L.add(y);} for(Symbol y:L){ try{ y.setName("STR_"+y.getAddress(),SourceType.USER_DEFINED); rn++; }catch(Exception e){} } println("rinominati "+rn);
 println("creati "+fs.size()+" mancati "+miss);
 int T=Integer.parseInt(a[2]); ExecutorService ex=Executors.newFixedThreadPool(T); ConcurrentHashMap<Integer,String> out=new ConcurrentHashMap<>(); java.util.concurrent.atomic.AtomicInteger n=new java.util.concurrent.atomic.AtomicInteger();
 for(int t=0;t<T;t++) ex.submit(()->{ DecompInterface d=new DecompInterface(); d.openProgram(currentProgram); int i; while((i=n.getAndIncrement())<fs.size()){ Function f=fs.get(i); try{ DecompileResults r=d.decompileFunction(f,60,monitor); out.put(i,"\n// ==== "+f.getName()+" @"+f.getEntryPoint()+"\n"+(r.getDecompiledFunction()==null?"// fail\n":r.getDecompiledFunction().getC())); }catch(Throwable e){out.put(i,"// err "+f.getName()+"\n");} } d.dispose(); });
 ex.shutdown(); ex.awaitTermination(3,TimeUnit.HOURS);
 try(PrintWriter w=new PrintWriter(a[1])){ for(int i=0;i<fs.size();i++) w.print(out.getOrDefault(i,"")); } println("fatto"); } }
