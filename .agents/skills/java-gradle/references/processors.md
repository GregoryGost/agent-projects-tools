# Lombok, MapStruct and Ebean

With modern javac, including 25, explicitly configure the processor path. For Lombok use matching `compileOnly` and `annotationProcessor` dependencies and test equivalents when needed. JDK 25 support starts in Lombok 1.18.40. Check generated constructors, null checks, equality and logging for records and entities.

Keep MapStruct API and processor versions aligned. With Lombok 1.18.16+ check `lombok-mapstruct-binding` on the processor path when mapping Lombok-generated members. Verify null strategies, unmapped targets and generated code on a fresh compile. Use the version-matched Ebean Query Bean generator and enhancement plugin. Do not rely on IDE-only weaving.
