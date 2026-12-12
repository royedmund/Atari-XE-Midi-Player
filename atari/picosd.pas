unit PicoSD;

{ Independent experimental MAD Pascal adapter for PICOSD.DRV.
  Only call in the foreground, with the original XL/XE OS ROM, IRQ/NMI
  vectors and POKEY serial configuration active. Not for stock MIDICar
  ROMOFF/IRQPATCH execution. No song data allocated in Atari RAM.
  Caller polls Service approximately every 8 PAL/NTSC frames.
  Not compiled with MAD Pascal yet. }

interface

const
  psIdle=0; psLoading=1; psPlaying=2; psStopping=3;
  psFinished=4; psFault=5;
var
  PicoReply: array[0..55] of Byte absolute $2300;
  PicoError, PicoCount, PicoTruncated, PicoPhase: Byte;
  PicoSlot, PicoUSB, PicoState, PicoPlayerError: Byte;
  PicoName: array[0..32] of Byte; { zero-terminated ASCII }
function PicoInit: Boolean;
function PicoRefresh: Boolean;
function PicoEntry(index: Byte): Boolean;
procedure PicoSelect(index: Byte);
procedure PicoService;
procedure PicoStop;
function PicoTracker: Boolean;

implementation
var
  Arg, Tries: Byte;

procedure Fault;
begin
  PicoPhase:=psFault;
end;

procedure ReadState;
begin
  PicoState:=PicoReply[4];
  PicoPlayerError:=PicoReply[5];
  PicoSlot:=PicoReply[6];
  PicoUSB:=PicoReply[7];
end;

function PicoInit: Boolean;
begin
  PicoPhase:=psIdle;
  asm
    jsr $2000
    sta PicoError
  end;
  Result:=PicoError=0;
  if not Result then Fault;
end;

function PicoRefresh: Boolean;
begin
  PicoCount:=0;
  PicoTruncated:=0;
  asm
    jsr $2003
    sta PicoError
  end;
  Result:=PicoError=0;
  if Result then
  begin
    PicoCount:=PicoReply[5];
    PicoTruncated:=PicoReply[7];
  end;
end;

function PicoEntry(index: Byte): Boolean;
var i: Byte;
begin
  PicoName[0]:=0;
  Arg:=index;
  asm
    lda Arg
    jsr $2006
    sta PicoError
  end;
  Result:=PicoError=0;
  if Result then
  begin
    for i:=0 to 31 do PicoName[i]:=PicoReply[8+i];
    PicoName[32]:=0;
  end;
end;

procedure PicoSelect(index: Byte);
begin
  if (PicoPhase=psPlaying) or (PicoPhase=psLoading) or
     (PicoPhase=psStopping) then exit;
  Arg:=index;
  asm
    lda Arg
    jsr $2009
    sta PicoError
  end;
  if PicoError<>0 then begin Fault; exit; end;
  ReadState;
  if (PicoPlayerError<>0) or ((PicoState<>1) and (PicoState<>2)) then
  begin Fault; exit; end;
  PicoPhase:=psLoading;
  Tries:=20;
end;

procedure PicoService;
begin
  if (PicoPhase<>psLoading) and (PicoPhase<>psPlaying) and
     (PicoPhase<>psStopping) then exit;
  asm
    jsr $2012
    sta PicoError
  end;
  if PicoError<>0 then begin Fault; exit; end;
  ReadState;
  if PicoPhase=psStopping then
  begin
    if PicoState<>3 then
    begin
      if PicoState=6 then Fault else PicoPhase:=psFinished;
      exit;
    end;
  end
  else if PicoPlayerError<>0 then begin Fault; exit; end;

  if PicoPhase=psLoading then
  begin
    if PicoState=2 then
    begin
      if (PicoUSB<>1) and (PicoUSB<>3) then begin Fault; exit; end;
      asm
        jsr $200c
        sta PicoError
      end;
      if PicoError<>0 then begin Fault; exit; end;
      ReadState;
      if PicoPlayerError<>0 then begin Fault; exit; end;
      if PicoState=3 then PicoPhase:=psPlaying
      else if PicoState=4 then PicoPhase:=psFinished
      else Fault;
      exit;
    end;
    if PicoState<>1 then begin Fault; exit; end;
  end
  else if PicoPhase=psPlaying then
  begin
    if (PicoState=4) or (PicoState=5) then PicoPhase:=psFinished
    else if PicoState<>3 then Fault;
    exit;
  end;
  if Tries>0 then Dec(Tries);
  if Tries=0 then Fault;
end;

procedure PicoStop;
begin
  asm
    jsr $200f
    sta PicoError
  end;
  if PicoError<>0 then begin Fault; exit; end;
  ReadState;
  PicoPhase:=psStopping;
  Tries:=20;
end;

function PicoTracker: Boolean;
begin
  asm
    jsr $2015
    sta PicoError
  end;
  Result:=PicoError=0;
end;

end.
